"""Checked-in fictional scenarios. No personal or connected data."""
from coach import Readiness, Run, Scenario, Topic, Workout


SCENARIOS = {
    "race-week": Scenario(
        "Fictional race week",
        (Topic.RACE, Topic.NUTRITION, Topic.TRAINING, Topic.DATA),
        readiness=Readiness.READY,
        minutes_available=30,
        workout=Workout(25, familiar=True),
        recent_runs=(Run(3, 18), Run(5, 28)),
        race="Saturday's fictional 5K",
        familiar_fuel="usual breakfast",
    ),
    "low-readiness": Scenario(
        "Fictional low-readiness day",
        (Topic.TRAINING, Topic.ACCOUNTABILITY),
        readiness=Readiness.LOW,
        minutes_available=20,
        workout=Workout(45, hard=True, familiar=True),
        barrier="an unpredictable work schedule",
    ),
    "missing-context": Scenario(
        "Fictional request with missing context", (Topic.TRAINING,)
    ),
    "restriction": Scenario(
        "Fictional restriction",
        (Topic.RACE, Topic.TRAINING),
        readiness=Readiness.READY,
        restriction=True,
        minutes_available=30,
        workout=Workout(25, familiar=True),
        race="a fictional 5K",
    ),
}
