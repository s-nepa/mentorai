import unittest

from tutor.engine import Curriculum, MasteryModel, build_path


class CurriculumTests(unittest.TestCase):
    def setUp(self) -> None:
        self.curriculum = Curriculum.load()

    def test_curriculum_is_valid_and_ordered(self) -> None:
        order = self.curriculum.order()
        self.assertEqual(len(order), len(self.curriculum.skills))
        for skill in self.curriculum.skills.values():
            for prereq in skill.prerequisites:
                self.assertLess(order.index(prereq), order.index(skill.id))

    def test_ready_respects_prerequisites(self) -> None:
        ready = {skill.id for skill in self.curriculum.ready({"syntax": 0.9})}
        self.assertIn("control", ready)
        self.assertNotIn("pandas", ready)


class PathTests(unittest.TestCase):
    def setUp(self) -> None:
        self.curriculum = Curriculum.load()

    def test_path_stays_within_budget(self) -> None:
        path = build_path(self.curriculum, {}, budget_minutes=120)
        self.assertGreater(len(path), 0)
        self.assertLessEqual(sum(step.minutes for step in path), 120)

    def test_mastered_skills_are_skipped(self) -> None:
        mastery = {skill_id: 0.95 for skill_id in self.curriculum.skills}
        self.assertEqual(build_path(self.curriculum, mastery), [])

    def test_path_does_not_start_from_locked_skill(self) -> None:
        path = build_path(self.curriculum, {}, budget_minutes=180)
        used: set[str] = set()
        for step in path:
            skill = self.curriculum.skills[step.skill_id]
            for prereq in skill.prerequisites:
                self.assertTrue(
                    prereq in used or prereq == step.skill_id,
                    f"{skill.id} выдан без пререквизита {prereq}",
                )
            used.add(step.skill_id)

    def test_weak_student_starts_with_explanation(self) -> None:
        path = build_path(self.curriculum, {"syntax": 0.1}, budget_minutes=120)
        self.assertEqual(path[0].kind, "explain")


class MasteryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.model = MasteryModel()

    def test_correct_answer_increases_mastery(self) -> None:
        self.assertGreater(self.model.update(0.4, True), 0.4)

    def test_wrong_answer_decreases_mastery(self) -> None:
        self.assertLess(self.model.update(0.4, False), 0.4)

    def test_bounds_are_respected(self) -> None:
        value = 0.9
        for _ in range(60):
            value = self.model.update(value, True)
        self.assertLessEqual(value, 0.99)

    def test_action_thresholds(self) -> None:
        self.assertEqual(self.model.next_action(0.2), "explain")
        self.assertEqual(self.model.next_action(0.6), "practice")
        self.assertEqual(self.model.next_action(0.85), "assess")

    def test_risk_grows_with_inactivity(self) -> None:
        self.assertNotEqual(
            self.model.risk(0.5, inactive_days=0),
            self.model.risk(0.5, inactive_days=20),
        )


if __name__ == "__main__":
    unittest.main()
