"""Ядро адаптивного AI-тьютора MentorAI.

Модуль намеренно не зависит от LLM и внешних сервисов: здесь проверяется
методика — граф навыков, персональный маршрут и пересчёт уровня освоения.
Генерация объяснений подключается отдельно (RAG + LLM) и в прототипе
заменена шаблонами.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path

# Порог, при котором пререквизит считается закрытым.
PREREQ_THRESHOLD = 0.6
# Уровень, выше которого навык считаем освоенным и не тратим на него время.
MASTERED_THRESHOLD = 0.8


@dataclass(frozen=True)
class Skill:
    """Навык в графе предметной области."""

    id: str
    name: str
    prerequisites: tuple[str, ...]
    difficulty: int
    minutes: int
    activities: dict[str, str]

    @property
    def base_minutes(self) -> int:
        return self.minutes


@dataclass(frozen=True)
class Step:
    """Один шаг персонального маршрута."""

    skill_id: str
    skill_name: str
    kind: str          # explain | practice | assess
    minutes: int
    reason: str

    def as_line(self) -> str:
        labels = {"explain": "разбор", "practice": "практика", "assess": "проверка"}
        return f"[{labels.get(self.kind, self.kind)}] {self.skill_name} — {self.minutes} мин"


class Curriculum:
    """Граф навыков с проверкой корректности."""

    def __init__(self, skills: dict[str, Skill], discipline: str, target: str) -> None:
        self.skills = skills
        self.discipline = discipline
        self.target = target
        self.validate()

    @classmethod
    def load(cls, path: str | Path | None = None) -> "Curriculum":
        path = Path(path) if path else Path(__file__).with_name("curriculum.json")
        raw = json.loads(path.read_text(encoding="utf-8"))
        skills = {
            item["id"]: Skill(
                id=item["id"],
                name=item["name"],
                prerequisites=tuple(item.get("prerequisites", ())),
                difficulty=int(item["difficulty"]),
                minutes=int(item["minutes"]),
                activities=dict(item.get("activities", {})),
            )
            for item in raw["skills"]
        }
        return cls(skills, raw.get("discipline", ""), raw.get("target", ""))

    def validate(self) -> None:
        for skill in self.skills.values():
            for prereq in skill.prerequisites:
                if prereq not in self.skills:
                    raise ValueError(f"Неизвестный пререквизит {prereq!r} у навыка {skill.id!r}")
        # Поиск циклов в глубину: граф должен быть ациклическим.
        state: dict[str, int] = {}

        def visit(node: str) -> None:
            if state.get(node) == 1:
                raise ValueError(f"Цикл в графе навыков вокруг {node!r}")
            if state.get(node) == 2:
                return
            state[node] = 1
            for prereq in self.skills[node].prerequisites:
                visit(prereq)
            state[node] = 2

        for node in self.skills:
            visit(node)

    def order(self) -> list[str]:
        """Топологический порядок: пререквизиты раньше зависимых навыков."""
        result: list[str] = []
        seen: set[str] = set()

        def visit(node: str) -> None:
            if node in seen:
                return
            for prereq in self.skills[node].prerequisites:
                visit(prereq)
            seen.add(node)
            result.append(node)

        for node in self.skills:
            visit(node)
        return result

    def ready(self, mastery: dict[str, float]) -> list[Skill]:
        """Навыки, чьи пререквизиты уже закрыты."""
        return [
            skill
            for skill in self.skills.values()
            if all(mastery.get(p, 0.0) >= PREREQ_THRESHOLD for p in skill.prerequisites)
        ]


class MasteryModel:
    """Упрощённый Bayesian Knowledge Tracing.

    slip  — вероятность ошибки при освоенном навыке;
    guess — вероятность угадать, не освоив навык;
    learn — вероятность освоить навык за одну попытку.
    """

    def __init__(self, slip: float = 0.10, guess: float = 0.20, learn: float = 0.15) -> None:
        self.slip = slip
        self.guess = guess
        self.learn = learn

    def update(self, mastery: float, correct: bool) -> float:
        mastery = min(max(mastery, 0.01), 0.99)
        if correct:
            posterior = (mastery * (1 - self.slip)) / (
                mastery * (1 - self.slip) + (1 - mastery) * self.guess
            )
        else:
            posterior = (mastery * self.slip) / (
                mastery * self.slip + (1 - mastery) * (1 - self.guess)
            )
        return round(min(0.99, posterior + (1 - posterior) * self.learn), 3)

    def next_action(self, mastery: float) -> str:
        if mastery < 0.4:
            return "explain"
        if mastery < 0.75:
            return "practice"
        return "assess"

    def risk(self, mastery: float, inactive_days: int = 0) -> str:
        """Грубая оценка риска отставания для панели преподавателя."""
        penalty = min(0.25, inactive_days * 0.03)
        score = (1 - mastery) + penalty
        if score >= 0.75:
            return "высокий"
        if score >= 0.45:
            return "средний"
        return "низкий"


def _activity_plan(mastery: float) -> list[str]:
    if mastery < 0.4:
        return ["explain", "practice"]
    if mastery < 0.75:
        return ["practice"]
    return ["assess"]


def build_path(
    curriculum: Curriculum,
    mastery: dict[str, float],
    budget_minutes: int = 180,
) -> list[Step]:
    """Собрать персональный маршрут под бюджет времени.

    Правила:
    1. Навык с освоением >= 0.8 пропускаем.
    2. Берём только навыки с закрытыми пререквизитами.
    3. Приоритет — слабые навыки, но сложные не вытесняют базу.
    4. Время на навык пропорционально дефициту освоения.
    """
    budget = budget_minutes
    steps: list[Step] = []
    remaining = dict(mastery)
    used: set[str] = set()

    while budget > 0:
        candidates = [
            skill
            for skill in curriculum.ready(remaining)
            if skill.id not in used and remaining.get(skill.id, 0.0) < MASTERED_THRESHOLD
        ]
        if not candidates:
            break

        def priority(skill: Skill) -> tuple[float, int]:
            deficit = 1 - remaining.get(skill.id, 0.0)
            return (-(deficit * (1 + 0.1 * skill.difficulty)), skill.difficulty)

        skill = sorted(candidates, key=priority)[0]
        current = remaining.get(skill.id, 0.0)
        needed = max(20, math.ceil(skill.base_minutes * (1 - current)))

        if budget < 20:
            break

        plan = _activity_plan(current)
        per_activity = max(10, math.ceil(needed / len(plan)))
        added = 0
        for kind in plan:
            chunk = min(per_activity, budget - added)
            if chunk <= 0:
                break
            steps.append(
                Step(
                    skill_id=skill.id,
                    skill_name=skill.name,
                    kind=kind,
                    minutes=chunk,
                    reason=(
                        f"освоение {current:.2f}: "
                        + ("нужен разбор перед практикой" if kind == "explain"
                           else "нужна практика до порога 0.75" if kind == "practice"
                           else "готов к проверке")
                    ),
                )
            )
            added += chunk
        budget -= added
        used.add(skill.id)
        # После практики считаем, что навык подрос в рамках занятия.
        remaining[skill.id] = min(0.95, current + 0.25)

        if added == 0:
            break

    return steps


def tutor_reply(skill: Skill, kind: str) -> str:
    """Шаблон ответа тьютора. В проде здесь RAG + LLM с цитатой на источник."""
    if kind == "explain":
        return f"{skill.name}: {skill.activities.get('explain', 'разбираем тему по шагам')}."
    if kind == "practice":
        return f"{skill.name}: {skill.activities.get('practice', 'практическое задание')}."
    return f"{skill.name}: {skill.activities.get('assess', 'проверка с рубрикой')}."
