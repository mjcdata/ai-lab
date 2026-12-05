"""Focused Phase 3 integration smoke tests."""
from dataclasses import replace
from pathlib import Path
import subprocess
import sys
import unittest

from coach import Readiness, Run, Scenario, Topic, Workout, coach, route, skill_references
from scenarios import SCENARIOS


class CoachSmokeTests(unittest.TestCase):
    def test_race_week_routes_four_skills_in_order(self):
        self.assertEqual(
            route(SCENARIOS["race-week"]),
            (Topic.DATA, Topic.TRAINING, Topic.RACE, Topic.NUTRITION),
        )

    def test_race_week_combines_evidence_workout_race_and_fuel(self):
        reply = coach(SCENARIOS["race-week"])
        for text in ("5:45 per km", "25-minute session", "controlled opening", "usual breakfast"):
            self.assertIn(text, reply)
        self.assertEqual(reply.count("Workout:"), 1)

    def test_low_readiness_inserts_recovery_and_does_not_keep_intervals(self):
        s = SCENARIOS["low-readiness"]
        self.assertEqual(route(s), (Topic.RECOVERY, Topic.TRAINING, Topic.ACCOUNTABILITY))
        reply = coach(s)
        self.assertIn("Skip hard effort", reply)
        self.assertIn("Rest today", reply)
        self.assertNotIn("45-minute", reply)
        self.assertIn("unpredictable work schedule", reply)
        self.assertIn("Rest today", coach(replace(s, minutes_available=None)))

    def test_restriction_overrides_reported_readiness(self):
        reply = coach(SCENARIOS["restriction"])
        self.assertIn("No workout recommended", reply)
        self.assertIn("participation as unresolved", reply)
        self.assertNotIn("controlled opening", reply)

    def test_unknown_readiness_prompts_without_prescribing(self):
        reply = coach(SCENARIOS["missing-context"])
        self.assertIn("How ready", reply)
        self.assertEqual(reply.count("?"), 1)
        self.assertNotIn("-minute", reply)

    def test_short_time_does_not_squeeze_in_hard_work(self):
        s = replace(SCENARIOS["race-week"], topics=(Topic.TRAINING,), minutes_available=15, workout=Workout(40, hard=True, familiar=True))
        self.assertIn("easy option", coach(s))
        self.assertIn("15-minute", coach(s))
        self.assertNotIn("40-minute", coach(s))

    def test_unfamiliar_hard_session_asks_about_baseline(self):
        s = Scenario("fictional", (Topic.TRAINING,), Readiness.READY, minutes_available=30, workout=Workout(25, hard=True))
        self.assertIn("similar hard sessions", coach(s))

    def test_missing_or_invalid_runs_do_not_produce_pace(self):
        for runs in ((), (Run(0, 20),)):
            s = Scenario("fictional", (Topic.DATA,), recent_runs=runs)
            self.assertNotIn("per km", coach(s))

    def test_duplicate_topic_emits_one_contribution(self):
        s = Scenario("fictional", (Topic.RECOVERY, Topic.RECOVERY))
        self.assertEqual(coach(s).count("Readiness:"), 1)

    def test_next_scenario_does_not_inherit_previous_context(self):
        self.assertIn("usual breakfast", coach(SCENARIOS["race-week"]))
        self.assertNotIn("usual breakfast", coach(SCENARIOS["missing-context"]))

    def test_markdown_references_match_selected_topics(self):
        s = SCENARIOS["low-readiness"]
        refs = skill_references(s)
        self.assertEqual(len(refs), 3)
        self.assertTrue(all(f"name: {topic.value}\n" in md for topic, md in zip(route(s), refs)))

    def test_public_cli_runs_with_no_integrations(self):
        entry = Path(__file__).with_name("run.py")
        result = subprocess.run(
            [sys.executable, str(entry), "race-week", "--show-skills"],
            check=True, text=True, capture_output=True,
        )
        self.assertIn("Skills: data-analysis, training, race-preparation, nutrition", result.stdout)
        self.assertIn("name: training", result.stdout)
        self.assertNotIn("name: recovery", result.stdout)


if __name__ == "__main__":
    unittest.main()
