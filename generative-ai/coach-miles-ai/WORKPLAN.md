# Coach Miles AI work plan

Phase reviews and verification results are kept in [Artifacts](artifacts/).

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

The [Phase 2 review](artifacts/phase-2.md) records ten guided walkthroughs for the five skills developed after the [Training pilot](skills/training/SKILL.md), plus four overlap checks. Runtime behavior was not tested in this phase.

**Approval checkpoint** — MJ authorized the Phase 3 text-only prototype with fictional runners. Additional integrations remain a separate decision.

## Phase 3 — Agent and data integration

- [x] Choose an offline, rules-based text runtime for fictional scenarios.
- [x] Integrate six coaching roles with temporary context and verify representative handoffs.
- [ ] Deferred: evaluate Apple Health only if MJ asks to include it. Any connection, data access, and retention design require separate approval.

The [Phase 3 review](artifacts/phase-3.md) records 12 passing smoke checks and the prototype’s limitations. No external integration was started.

**Approval checkpoint** — MJ authorized Phase 4 validation of the offline prototype. No human-runner data, integrations, or deployment were authorized.

## Phase 4 — Testing and validation

- [x] Evaluate routing, plan adaptation, and conflicting or missing context using synthetic runner scenarios.
- [x] Check coaching boundaries, privacy handling, and consistency across skills in the offline prototype.
- [x] Document findings and unresolved limitations in the [Phase 4 validation report](artifacts/phase-4.md).

**Approval checkpoint** — Review the evidence and decide whether the coach is ready for use.
