# Coach Miles AI

Coach Miles AI is an adaptive running coach. It aims to help runners make practical training decisions as their fitness, health, availability, goals, and race schedule change.

## Run locally

From this project directory, use Python 3.10 or newer. No installation, API key, or data download is needed.

```sh
python3 prototype/run.py race-week
python3 -m unittest discover -s prototype -v
```

Try `low-readiness`, `missing-context`, or `restriction` instead of `race-week`. Add `--show-skills` to see the selected Markdown references. The prototype runs checked-in fictional scenarios using rules, not a language model.

## Objectives

- Translate a runner's current circumstances into manageable training and recovery choices.
- Explain how recent training and runner feedback affect the next recommendation.
- Develop and review each coaching capability independently.

## Architecture

[AGENTS.md](AGENTS.md) defines the coach's role, shared coaching principles, and how to select skills. Each skill has a focused purpose and describes its inputs, decisions, and outputs. The coach combines relevant skill outputs into one recommendation when a request spans several areas.

Permanent instructions live in Git. Current runner context, such as recent workouts, health constraints, and race dates, is supplied during use. Keep personal health information out of repository files, fixtures, commits, and review materials. Apple Health is a candidate for future integration, subject to approval of access, consent, and data handling.

## Intended capabilities

| Skill | Role |
| --- | --- |
| [Training](skills/training/SKILL.md) | Propose or adjust runs and training plans. |
| [Data analysis](skills/data-analysis/SKILL.md) | Summarize workout trends and explain data gaps. |
| [Nutrition](skills/nutrition/SKILL.md) | Help plan general fueling and hydration around running. |
| [Recovery](skills/recovery/SKILL.md) | Help adjust activity based on reported readiness. |
| [Race preparation](skills/race-preparation/SKILL.md) | Prepare for a target event with pacing and race-week planning. |
| [Accountability](skills/accountability/SKILL.md) | Review commitments and agree on a manageable next step. |

See the [Phase 2 review](artifacts/phase-2.md), [Phase 3 review](artifacts/phase-3.md), [Phase 4 validation](artifacts/phase-4.md), and [work plan](WORKPLAN.md) for progress, verification, and approval checkpoints.
