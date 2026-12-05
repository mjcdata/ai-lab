# Coach Miles AI

Coach Miles AI is an adaptive running coach. It aims to help runners make practical training decisions as their fitness, health, availability, goals, and race schedule change.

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

Phase 2 skill definitions are ready for review. See the [Phase 2 review](PHASE-2-REVIEW.md) for the fictional cases and proposed handoffs, and the [work plan](WORKPLAN.md) for the approval checkpoints. No integrated coach has been built.
