"""Offline Coach Miles prototype for fictional runner scenarios."""
from dataclasses import dataclass
from enum import Enum
from pathlib import Path


class Topic(str, Enum):
    DATA = "data-analysis"
    RECOVERY = "recovery"
    TRAINING = "training"
    RACE = "race-preparation"
    NUTRITION = "nutrition"
    ACCOUNTABILITY = "accountability"


class Readiness(str, Enum):
    READY = "ready"
    LOW = "low"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class Workout:
    minutes: int
    hard: bool = False
    familiar: bool = False


@dataclass(frozen=True)
class Run:
    kilometres: float
    minutes: float


@dataclass(frozen=True)
class Scenario:
    name: str
    topics: tuple[Topic, ...]
    readiness: Readiness = Readiness.UNKNOWN
    restriction: bool = False
    minutes_available: int | None = None
    workout: Workout | None = None
    recent_runs: tuple[Run, ...] = ()
    race: str | None = None
    familiar_fuel: str | None = None
    barrier: str | None = None


def route(scenario: Scenario) -> tuple[Topic, ...]:
    """Select requested topics once; add Recovery before unsafe or uncertain efforts."""
    selected = set(scenario.topics)
    if selected & {Topic.TRAINING, Topic.RACE} and (
        scenario.restriction or scenario.readiness is not Readiness.READY
    ):
        selected.add(Topic.RECOVERY)
    return tuple(topic for topic in Topic if topic in selected)


def _data(s: Scenario) -> str:
    if not s.recent_runs or any(run.kilometres <= 0 or run.minutes <= 0 for run in s.recent_runs):
        return "Data: What comparable runs did you record, with valid distance and moving time?"
    seconds = round(
        60 * sum(run.minutes for run in s.recent_runs)
        / sum(run.kilometres for run in s.recent_runs)
    )
    minutes, seconds = divmod(seconds, 60)
    return (
        f"Data: {len(s.recent_runs)} comparable recorded run(s) average "
        f"{minutes}:{seconds:02d} per km using moving time. "
        "These records alone do not establish a trend."
    )


def _readiness_constraint(s: Scenario) -> str | None:
    if s.restriction:
        return "restriction"
    if s.readiness is not Readiness.READY:
        return s.readiness.value
    return None


def _recovery(constraint: str | None) -> str:
    if constraint == "restriction":
        return "Readiness: Follow the stated restriction and seek the appropriate professional guidance before resuming."
    if constraint == "low":
        return "Readiness: Skip hard effort for now; reassess when readiness returns to your usual baseline."
    if constraint == "unknown":
        return "Readiness: Avoid hard effort until readiness is known."
    return "Readiness: No constraint was reported. Reassess if that changes."


def _training(s: Scenario, constraint: str | None) -> str:
    if constraint == "restriction":
        return "Workout: No workout recommended while the restriction applies."
    if constraint == "unknown":
        return "Workout: How ready do you feel compared with a normal day?"
    if constraint == "low":
        return "Workout: Leave the planned session for another day. Rest today and reassess before the next session."
    if s.minutes_available is None:
        return "Workout: How much time do you have for the session?"
    if s.minutes_available <= 0:
        return "Workout: Skip today's session rather than trying to make it up."
    if s.workout is None:
        return "Workout: What session are you considering?"
    w = s.workout
    if w.hard and not w.familiar:
        return "Workout: What similar hard sessions have you completed recently?"
    if s.minutes_available < w.minutes:
        return f"Workout: Replace the planned session with an easy option that fits your {s.minutes_available}-minute window."
    if w.familiar:
        return f"Workout: Keep the familiar {w.minutes}-minute session without adding volume or intensity."
    return "Workout: What recent session would be a useful baseline?"


def _race(s: Scenario, constraint: str | None) -> str:
    if constraint == "restriction":
        return "Race: Treat participation as unresolved while the restriction applies."
    if not s.race:
        return "Race: What's the event distance and date?"
    if constraint is not None:
        return f"Race: Keep the plan for {s.race} provisional until readiness is clearer; don't commit to a pace."
    return f"Race: For {s.race}, confirm arrival and start details and use a controlled opening effort rather than an unsupported pace target."


def _nutrition(s: Scenario) -> str:
    if s.familiar_fuel:
        return f"Fuel: Stick with your practiced option ({s.familiar_fuel}) rather than trying something new on race day."
    return "Fuel: Which familiar food or drink has worked for a comparable session?"


def _accountability(s: Scenario) -> str:
    if s.barrier:
        return f"Follow-through: You reported {s.barrier} as the barrier. What's one manageable change you'd like to try?"
    return "Follow-through: What happened with your last commitment?"


def _contributions(s: Scenario) -> dict[Topic, str]:
    constraint = _readiness_constraint(s)
    handlers = {
        Topic.DATA: lambda: _data(s),
        Topic.RECOVERY: lambda: _recovery(constraint),
        Topic.TRAINING: lambda: _training(s, constraint),
        Topic.RACE: lambda: _race(s, constraint),
        Topic.NUTRITION: lambda: _nutrition(s),
        Topic.ACCOUNTABILITY: lambda: _accountability(s),
    }
    return {topic: handlers[topic]() for topic in route(s)}


def coach(scenario: Scenario) -> str:
    """Return one response, with each selected skill contributing at most once."""
    contributions = _contributions(scenario)
    if not contributions:
        return "What would you like help with for your next run?"
    return "\n".join(contributions.values())


def skill_references(scenario: Scenario) -> tuple[str, ...]:
    """Load only the routed skill references for human inspection."""
    root = Path(__file__).resolve().parent.parent / "skills"
    return tuple((root / topic.value / "SKILL.md").read_text(encoding="utf-8") for topic in route(scenario))
