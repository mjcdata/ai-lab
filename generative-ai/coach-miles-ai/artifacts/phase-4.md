# Coach Miles AI Phase 4 validation

## Readiness recommendation

Use the current prototype as an offline demo for fictional runners. Do not treat it as ready for real runners. It uses structured scenarios and Python rules, not free-form conversation or a language model. This phase did not evaluate advice quality for real runners, live model behavior, connected data, or production operation.

## What was tested

Ran nine new regression checks against the Phase 3 code first. Across four tests, the checks exposed three issues: multiple follow-up questions could appear at once; an invalid planned workout duration could be echoed as a recommendation; non-finite run data could cause a crash or a misleading pace.

Fixed those issues and ran all 21 checks on Python 3.12. All passed, including the 12 earlier integration smoke checks. The nine new checks cover:

- Competing questions: keep useful observations and ask one question, with a workout or readiness decision ahead of less urgent topics.
- Missing information: keep a valid workout recommendation when a separate race detail is missing.
- Invalid measurements and durations: ask for valid values instead of computing a misleading pace or recommending an invalid session.
- Restrictions and overlaps: a stated restriction overrides readiness and prevents a workout recommendation even when all six roles are requested. Topic order and duplicates do not change the response.
- Evidence and privacy boundaries: no-goal requests ask rather than guessing; the response path passed checks with file and socket access blocked. The CLI accepts only checked-in fictional scenarios.

Ran the four documented command-line scenarios separately: race week, low readiness, missing context, and a stated restriction. No runner records, integrations, or deployment were used.

## Reproduce

From the Coach Miles project directory:

```sh
python3 -m unittest discover -s prototype -v
python3 prototype/run.py missing-context
```

## Recommended next decision

If the demo is worth continuing, approve a small trial with more fictional inputs phrased in plain language. Measure how often the coach selects the right skills and asks the right single question before considering real data, a model provider, or deployment. None of that work is started.
