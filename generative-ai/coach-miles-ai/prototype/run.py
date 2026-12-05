"""Run Coach Miles with a checked-in fictional scenario."""
import argparse

from coach import coach, route, skill_references
from scenarios import SCENARIOS


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", choices=SCENARIOS)
    parser.add_argument(
        "--show-skills", action="store_true", help="Show the selected Markdown references."
    )
    args = parser.parse_args()
    scenario = SCENARIOS[args.scenario]
    print(scenario.name)
    print("Skills:", ", ".join(topic.value for topic in route(scenario)))
    print()
    print(coach(scenario))
    if args.show_skills:
        for reference in skill_references(scenario):
            print()
            print(reference.rstrip())


if __name__ == "__main__":
    main()
