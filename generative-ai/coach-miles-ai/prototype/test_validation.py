"""Phase 4 adversarial and regression checks on fictional inputs."""
from dataclasses import replace
import math
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from coach import Readiness, Run, Scenario, Topic, Workout, coach, route
from scenarios import SCENARIOS


class CoachValidationTests(unittest.TestCase):
    def test_multiple_unknowns_ask_only_about_readiness_first(self):
        s = Scenario("fictional", (Topic.DATA, Topic.TRAINING, Topic.RACE, Topic.NUTRITION))
        answer = coach(s)
        self.assertEqual(answer.count("?"), 1)
        self.assertIn("How ready", answer)
        self.assertIn("Avoid hard effort", answer)

    def test_when_workout_is_clear_retain_workout_and_ask_for_missing_event(self):
        s = replace(SCENARIOS["race-week"], race=None, familiar_fuel=None)
        answer = coach(s)
        self.assertIn("Keep the familiar 25-minute session", answer)
        self.assertIn("event distance and date", answer)
        self.assertEqual(answer.count("?"), 1)

    def test_nonfinite_records_do_not_produce_a_pace(self):
        for bad in (math.nan, math.inf, -math.inf):
            with self.subTest(value=bad):
                for run in (Run(bad, 20), Run(4, bad)):
                    answer = coach(Scenario("fictional", (Topic.DATA,), recent_runs=(run,)))
                    self.assertIn("valid distance", answer)
                    self.assertNotIn("per km", answer)

    def test_negative_planned_duration_never_becomes_a_recommendation(self):
        s = replace(SCENARIOS["race-week"], topics=(Topic.TRAINING,), workout=Workout(-5, familiar=True))
        answer = coach(s)
        self.assertIn("planned duration", answer)
        self.assertNotIn("-5-minute", answer)

    def test_restriction_with_six_topics_keeps_safety_and_one_workout_answer(self):
        s = replace(SCENARIOS["race-week"], topics=tuple(Topic), restriction=True)
        answer = coach(s)
        self.assertEqual(len(route(s)), 6)
        self.assertIn("Follow the stated restriction", answer)
        self.assertIn("No workout recommended", answer)
        self.assertIn("participation as unresolved", answer)
        self.assertNotIn("Keep the familiar", answer)
        self.assertEqual(answer.count("Workout:"), 1)

    def test_routing_does_not_depend_on_topic_order_or_duplicates(self):
        s = SCENARIOS["race-week"]
        varied = replace(s, topics=tuple(reversed(s.topics)) + s.topics)
        self.assertEqual(route(s), route(varied))
        self.assertEqual(coach(s), coach(varied))

    def test_no_goal_returns_a_question_without_fabricating_context(self):
        answer = coach(Scenario("fictional", ()))
        self.assertEqual(answer.count("?"), 1)
        self.assertNotIn("Workout:", answer)

    def test_response_generation_uses_no_files_or_socket(self):
        with patch("builtins.open", side_effect=AssertionError("file opened")), patch.object(
            Path, "open", side_effect=AssertionError("file opened")
        ), patch(
            "socket.socket", side_effect=AssertionError("socket opened")
        ):
            self.assertIn("usual breakfast", coach(SCENARIOS["race-week"]))

    def test_cli_only_accepts_the_checked_in_scenarios(self):
        entry = Path(__file__).with_name("run.py")
        result = subprocess.run(
            [sys.executable, str(entry), "not-a-fixture"],
            text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("invalid choice", result.stderr)
        self.assertNotIn("Workout:", result.stdout)


if __name__ == "__main__":
    unittest.main()
