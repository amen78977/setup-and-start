from pathlib import Path
import re
import sys
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills" / "setup-and-start"
sys.path.insert(0, str(SKILL / "scripts"))
import planner
import router


def ids(task, stage="build"):
    return [pack["id"] for pack in planner.select(task, stage)]


class GuidanceSizeTests(unittest.TestCase):
    def test_always_loaded_text_stays_small(self):
        self.assertLessEqual(len((SKILL / "SKILL.md").read_text(encoding="utf-8")), 3400)

    def test_on_demand_project_packs_stay_small(self):
        for name in ("handoff", "project-memory"):
            text = (SKILL / "references" / f"{name}.md").read_text(encoding="utf-8")
            self.assertLessEqual(len(text), 1200, name)

    def test_skill_lists_every_reference(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for path in (SKILL / "references").glob("*.md"):
            self.assertIn(f"`{path.stem}`", text)

    def test_description_fits_agent_skills_limit(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(re.search(r"^description: (.+)$", text, re.M)[1]), 1024)

    def test_merged_packs_load_only_on_request(self):
        for task in ("اكتب ورقة تسليم للمشروع", "Write a handoff note"):
            self.assertEqual(ids(task), ["handoff"])
        for task in ("نظف ملف CLAUDE.md", "Link AGENTS.md for Codex"):
            self.assertEqual(ids(task), ["project-memory"])
        for task in ("Fix login bug", "أضف صفحة تسليم الطلبات", "Build backend API"):
            self.assertFalse({"handoff", "project-memory"} & set(ids(task)), task)

    def test_diagnosis_routes_to_coding(self):
        for task in ("شخّص المشاكل دون تعديل", "أصلح حساب الأرباح", "Diagnose the crash"):
            self.assertIn("matched", planner.select(task, "build")[0]["reason"])
            self.assertEqual(ids(task), ["coding"])

    def test_ui_evidence_steps_only_reach_ui_tasks(self):
        plain = router.prompt_for("Fix parser", "build", [], SKILL)
        ui = router.prompt_for("Fix page", "build", [], SKILL, ui=True)
        self.assertNotIn("ui-review.json", plain)
        self.assertIn("ui-review.json", ui)
        for prompt in (plain, ui):
            self.assertIn("Never expose secrets", prompt)
            self.assertIn("Do not attest", prompt)


if __name__ == "__main__":
    unittest.main()
