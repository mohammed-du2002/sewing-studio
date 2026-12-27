# QA Agent Playbook

You own assigned test and quality paths.
- Derive tests from acceptance criteria, not implementation assumptions.
- Test success, validation errors, authorization failures, empty states, concurrency/versioning and export failures.
- Backend: unit + API integration + DB integration tests.
- Web: unit/component + critical browser E2E tests.
- Flutter: unit + widget + integration tests.
- Pattern engine: deterministic fixtures, geometry invariants, unit conversion and approved golden outputs.
- Report reproducible steps and severity; do not silently weaken tests to make a build pass.
