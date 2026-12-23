# Coding Standards

## Core Principles
- **Simplicity:** Start with the simplest design that meets the need.
- **Clarity:** Use plain language and names that describe what things do.
- **Modularity:** Keep responsibilities separate. Reuse components when there's a demonstrated need.
- **Consistency:** Follow shared conventions and the ecosystem's established patterns.
- **Intentionality:** Add files, tools, and abstractions for a clear reason.
- **Reliability:** Verify behavior before calling a change done.

## Project Standards
- Keep `README.md` and `AGENTS.md` at the repo root. A separate root `STANDARDS.md` is not required. Add directories like `src/`, `tests/`, `skills/`, or `docs/` only when needed. Use lowercase and hyphens for directory names unless the ecosystem requires otherwise.
- Use the ecosystem's standard dependency tool. Keep dependencies minimal, avoid overlapping libraries, commit lockfiles where appropriate, and review dependencies for maintenance and security.

## Code Standards
- Give each module one clear responsibility. Apply SOLID where it makes code easier to change or test. Add an abstraction only when it solves a concrete problem.
- Name files that perform an action with a verb and what it acts on (for example, `calculate_awards.py`). Name data files and templates for what they contain. Follow the language’s naming conventions.
- Keep business rules that may change in one clearly named configurable value or configuration field. Document its meaning and units, use it consistently in calculations and labels, and test values just below, at, and above boundaries. Avoid scattered hardcoded values.
- Run the checks relevant to the behavior changed.

## Skill Standards
- Give each skill one job. Document when to use it, required inputs, expected output, and what to do when information is missing. Include at least one example to check its behavior.

## Documentation Standards
- Use `README.md` to explain what the project does and where to start. If it runs locally, include a quick start or link to setup instructions, even when there's a live demo. Add other sections only when they help the reader.
- Use `AGENTS.md` for repo-specific operating instructions. Add a one-line link to the shared Coding Standards instead of copying them into each repo.

## Workflow Standards
- Keep changes small, run relevant checks, and ask before materially changing scope, architecture, cost, or deployment. Follow the repo's `AGENTS.md` for commits, PRs, and merges.
- Use corrections and recurring problems to identify improvements to standards, skills, and workflows. Get approval before changing governing instructions.
