# Coach Miles AI work plan

Coach Miles delivers portable Markdown coaching skills for use with an existing LLM. A chatbot, app, or separate runtime is outside scope. Review materials are in [Artifacts](artifacts/).

## User stories and acceptance checks

- **Start from the repository.** As a runner, I want to point my LLM at Coach Miles and describe my situation, so I can get help without learning the skill names. **Pass:** With repository access, the LLM opens the Coach Miles `AGENTS.md`, loads the relevant skill instructions, and responds without asking the runner to pick a skill.
- **Handle a request that spans skills.** As a runner, I want one answer even when my question covers more than one topic. **Pass:** For a fictional race-preparation request that also asks about familiar fuel, the LLM uses Race Preparation and Nutrition and gives one coherent answer without duplicating advice.
- **Be clear when access is missing.** As a runner whose LLM cannot open the link, I want a simple fallback. **Pass:** The LLM says it cannot read the repo, asks for the Coach Miles folder or a checkout, and does not claim it used skills it could not read. The runner does not need to choose which skill to send.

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

- [x] Document the repository-first workflow and whole-folder fallback in the [README](README.md).
- [ ] Select two LLMs and agree on a shared set of fictional cases and pass criteria before testing.

## Phase 4 — Validate across LLMs

- [ ] Give two repo-capable LLMs the same repo entry point and fictional runner requests; check which skills they select and load. Evaluate the access fallback separately.
- [ ] Compare decisions, questions asked, and coaching boundaries against the same checklist. Wording does not need to match.
- [ ] Record findings and update the skills where the evidence supports it.

**Approval checkpoint** — Review the cross-model evidence before claiming the skills are validated across LLMs.
