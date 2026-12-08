"""Демонстрация прототипа: два студента с разной диагностикой."""

from __future__ import annotations

import sys

from tutor.engine import Curriculum, MasteryModel, build_path, tutor_reply


PROFILES = {
    "Аня (сильная база, тормозит на таблицах)": {
        "syntax": 0.91,
        "control": 0.84,
        "functions": 0.72,
        "files": 0.55,
        "numpy": 0.35,
    },
    "Борис (пропустил начало курса)": {
        "syntax": 0.38,
        "control": 0.20,
    },
}


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    curriculum = Curriculum.load()
    model = MasteryModel()

    print("=" * 74)
    print("MentorAI — прототип адаптивного маршрута")
    print(f"Дисциплина: {curriculum.discipline}")
    print(f"Цель: {curriculum.target}")
    print("=" * 74)

    for name, mastery in PROFILES.items():
        print(f"\nСтудент: {name}")
        print(f"Диагностика: {mastery}")

        path = build_path(curriculum, mastery, budget_minutes=180)
        total = sum(step.minutes for step in path)
        print(f"Маршрут на {total} мин ({len(path)} шагов):")
        for index, step in enumerate(path, 1):
            print(f"  {index}. {step.as_line()} — {step.reason}")

        if path:
            first = path[0]
            skill = curriculum.skills[first.skill_id]
            print(f"Ответ тьютора: {tutor_reply(skill, first.kind)}")
            before = mastery.get(first.skill_id, 0.0)
            after = model.update(before, correct=True)
            print(
                f"Уровень навыка '{first.skill_name}': "
                f"{before:.2f} -> {after:.2f} (верный ответ)"
            )
            wrong = model.update(before, correct=False)
            print(f"  если ошибка: {before:.2f} -> {wrong:.2f}")
            print(
                f"Следующее действие: {model.next_action(after)}, "
                f"риск: {model.risk(after)}"
            )

    print("\nЗаметка: LLM не подключена, ответы тьютора — шаблоны.")
    print("Экономика и метрики в docs/ — проектные допущения, не факт.")


if __name__ == "__main__":
    main()
