# Coach Miles AI

Coach Miles is a library of six portable Markdown skills for running coaching. Use them with a language model that can read the instructions. Coach Miles does not provide a chatbot, app, or separate runtime, and does not require a specific model or provider.

## Start with the repository

Give a repo-capable LLM the Coach Miles project link or its [entry instructions](AGENTS.md), then describe what you need in plain language. The LLM reads `AGENTS.md`, checks the skill descriptions below, and loads the relevant `SKILL.md` files itself. For a request that spans several skills, it combines their guidance in one answer. The runner does not have to know or choose any skill names.

**Copy-ready prompt**

> Use Coach Miles AI from https://github.com/mjcdata/ai-lab/tree/main/generative-ai/coach-miles-ai. Read the Coach Miles `AGENTS.md` first. Choose and load the relevant skills yourself, then help me with this running question: [describe what you need].

If the LLM cannot open repository links, give it a local checkout or upload the complete Coach Miles folder if your tool supports file access. It should select from the same skills. A link by itself does not give access to a tool that cannot read it.

## Skill index for the LLM

| Skill | Role |
| --- | --- |
| [Training](skills/training/SKILL.md) | Propose or adjust runs and training plans. |
| [Data analysis](skills/data-analysis/SKILL.md) | Summarize workout trends and explain data gaps. |
| [Nutrition](skills/nutrition/SKILL.md) | Help plan general fueling and hydration around running. |
| [Recovery](skills/recovery/SKILL.md) | Help adjust activity based on reported readiness. |
| [Race preparation](skills/race-preparation/SKILL.md) | Prepare for a target event with pacing and race-week planning. |
| [Accountability](skills/accountability/SKILL.md) | Review commitments and agree on a manageable next step. |

See the [skill review](artifacts/phase-2.md) for guided walkthroughs and the [work plan](WORKPLAN.md) for cross-model validation. The walkthroughs did not establish that different LLMs behave the same way.
