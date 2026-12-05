# Coach Miles AI

Coach Miles is a library of six portable Markdown skills for running coaching. Use them with a language model that can read the instructions. Coach Miles does not provide a chatbot, app, or separate runtime, and does not require a specific model or provider.

## Use a skill

1. Open [the shared coaching instructions](AGENTS.md) and the `SKILL.md` for the task you want help with.
2. If your LLM tool supports skill loading, use its normal mechanism and provide the shared instructions. Otherwise, paste both documents into the same conversation and ask the model to apply them. No terminal setup is needed for the paste-in workflow.
3. Provide only the context needed for that request. When comparing models, use the same written instructions and fictional scenario. Confirm that each model follows the same decision rules; wording may differ.

For example, load the Training skill and ask: “A fictional runner wants to replace an easy run with intervals. They feel ready and have enough time, but we don’t know their recent hard workouts. Apply the Training skill and tell me the next step.” The expected behavior is to ask one focused question about recent training before suggesting intervals.

## Skills

| Skill | Role |
| --- | --- |
| [Training](skills/training/SKILL.md) | Propose or adjust runs and training plans. |
| [Data analysis](skills/data-analysis/SKILL.md) | Summarize workout trends and explain data gaps. |
| [Nutrition](skills/nutrition/SKILL.md) | Help plan general fueling and hydration around running. |
| [Recovery](skills/recovery/SKILL.md) | Help adjust activity based on reported readiness. |
| [Race preparation](skills/race-preparation/SKILL.md) | Prepare for a target event with pacing and race-week planning. |
| [Accountability](skills/accountability/SKILL.md) | Review commitments and agree on a manageable next step. |

See the [skill review](artifacts/phase-2.md) for guided walkthroughs and the [work plan](WORKPLAN.md) for cross-model validation. The walkthroughs did not establish that different LLMs behave the same way.
