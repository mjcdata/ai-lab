# Coach Miles AI work plan

## Phase 1 — Project foundation

- [x] Review the lab's instructions, README, and project layout.
- [x] Create the project README, coaching instructions, and phased work plan.
- [x] Scaffold all six skills with Agent Skills metadata and preliminary decision guidance.
- [x] Record how coaching instructions, runner context, and future integrations are handled.
- [x] Validate the file layout, relative links, and skill metadata.

**Approval checkpoint** — Review Phase 1 through the pull request. Start Phase 2 only after explicit approval.

## Phase 2 — Individual skill development

- [ ] Define the input, output, and decision criteria for each skill independently.
- [ ] Develop and review each skill using synthetic scenarios.
- [ ] Resolve overlapping responsibilities and agree on how skill outputs are shared.

**Training pilot:** [Training](skills/training/SKILL.md) now defines when to ask, adjust, or keep a workout. Reviewed independently with three fictional cases. Runtime routing and other skills remain out of scope for this pilot.

**Approval checkpoint** — Review each skill independently. Approve the skill set and proposed integration scope before Phase 3.

## Phase 3 — Agent and data integration

- [ ] Choose an agent runtime and define how it selects skills and passes temporary runner context.
- [ ] Integrate skills with runner-supplied context and verify handoffs.
- [ ] Evaluate Apple Health as a potential data source. Obtain explicit approval for any connection and its consent, data access, and retention design.

**Approval checkpoint** — Approve the integrated scope and validation plan before Phase 4.

## Phase 4 — Testing and validation

- [ ] Evaluate routing, plan adaptation, and conflicting or missing context using synthetic runner scenarios.
- [ ] Check coaching boundaries, privacy handling, and consistency across skills.
- [ ] Document findings and unresolved limitations.

**Approval checkpoint** — Review the evidence and decide whether the coach is ready for use.
