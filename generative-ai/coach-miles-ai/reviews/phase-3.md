# Coach Miles AI Phase 3 review

## Outcome

The offline Python prototype routes fictional requests to the relevant coaching roles, shares readiness constraints, and gives one combined text response. It uses the Python standard library only. There are no model calls, external services, or retained runner records. Run it from the Coach Miles project with the commands in the [README](../README.md).

## Design decisions

- The example scenarios supply structured topics and temporary context. The router adds Recovery when a workout or race decision encounters low or unknown readiness or a stated restriction.
- Recovery supplies the readiness constraint. Training and Race Preparation both honor it. Data Analysis, Nutrition, and Accountability contribute evidence, a familiar fueling cue, or a follow-through question as requested. One contribution per routed topic is assembled in a fixed order.
- `--show-skills` loads the selected [skill references](../skills/) for inspection. The prototype uses explicit Python rules; it does not run Markdown instructions through a model or understand free-form chat. Edits to the Markdown do not automatically change runtime behavior.

## Verification

Ran `python3 -m unittest discover -s prototype -v` with Python 3.12. All 12 checks passed. They covered topic order, a combined race-week response, recovery-to-workout handoffs, restrictions overriding readiness, missing inputs, short sessions, unfamiliar hard workouts, invalid data, duplicate topics, context isolation, matching skill references, and the command-line entry point.

Also ran `python3 prototype/run.py race-week`. It returned four sections in one response, including a weighted pace of 5:45/km for two fictional runs, the familiar workout, a race preparation cue, and familiar fuel. This is a representative check, not the broader Phase 4 evaluation.

## Stop point

Review the rules-based prototype before starting Phase 4. I recommend testing more conflicting requests and identifying which inputs become awkward without natural language. If that evidence favors a language model, choose and approve a runtime separately. Apple Health, personal data, integrations, and deployment are not included.
