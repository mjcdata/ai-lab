# Coach Miles AI work plan

Coach Miles delivers portable Markdown coaching skills for use with an existing LLM. A chatbot, app, or separate runtime is outside scope. Review materials are in [Artifacts](artifacts/).

## Phase 1 — Project foundation

- [x] Review the lab's instructions, README, and project layout.
- [x] Create the project README, coaching instructions, and phased work plan.
- [x] Scaffold all six skills with Agent Skills metadata and preliminary decision guidance.
- [x] Record how coaching instructions, runner context, and future integrations are handled.
- [x] Validate the file layout, relative links, and skill metadata.

**Approval checkpoint** — Review Phase 1 through the pull request. Start Phase 2 only after explicit approval.

## Phase 2 — Individual skill development

- [x] Define the inputs, outputs, and decision criteria for all six skills independently.
- [x] Develop and review each skill with fictional scenarios.
- [x] Document the proposed boundaries and handoffs between skills.

The [Phase 2 review](artifacts/phase-2.md) records ten guided walkthroughs for the five skills developed after the [Training pilot](skills/training/SKILL.md), plus four overlap checks. Different LLMs were not tested in this phase.

## Phase 3 — Prepare for portable use

- [x] Document skill loading and a copy-and-paste workflow in the [README](README.md).
- [ ] Select two LLMs and agree on a shared set of fictional cases and pass criteria before testing.

## Phase 4 — Validate across LLMs

- [ ] Run the same fictional inputs and skill instructions in two different LLMs.
- [ ] Compare decisions, questions asked, and coaching boundaries against the same checklist. Wording does not need to match.
- [ ] Record findings and update the skills where the evidence supports it.

**Approval checkpoint** — Review the cross-model evidence before claiming the skills are validated across LLMs.
