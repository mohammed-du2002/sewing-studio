# Sewing Studio — Repository Agent Rules

## Mission
Build Sewing Studio as a modular monolith with web (Next.js), mobile (Flutter), backend (FastAPI), PostgreSQL, SQLAlchemy 2.x and Alembic.

## Repository map
- Product spec: `docs/product/` (FSD v1.0 is a draft).
- Architecture and audit: `docs/architecture/`.
- Decision log: `docs/adr/`. Proposed ADRs are not approved contracts.
- Agent playbooks: `standards/`, indexed from `docs/agent-playbooks/README.md`.
- API notes: `docs/api/`. The runnable baseline exposes `GET /health` only.
- Local stack: root `compose.yaml` and `.env.example`.

## Before every task
1. Read this file.
2. Read `docs/AI_AGENT_DEVELOPMENT_PLAN.md`.
3. Read the FSD and relevant ADR/module spec.
4. Inspect current code before proposing edits.
5. Confirm task scope and allowed paths.

## Non-negotiable rules
- Never commit directly to `main`.
- Work only in assigned paths.
- Do not overwrite another agent's work.
- Do not change shared API/schema/database contracts without approval.
- Do not invent sewing measurement definitions or drafting formulas.
- Do not represent demo geometry as a valid cutting pattern.
- Do not put business logic in FastAPI routes, React components, or Flutter widgets.
- Do not expose ORM models as API response models.
- Enforce ownership and authorization server-side.
- Never log body measurements or secrets.
- Use millimetres internally in pattern calculations.
- Preserve immutable template and pattern versions.
- Add tests for every behavior and bug fix.
- Do not add dependencies without explaining necessity, license, and maintenance impact.
- Keep changes focused; no unrelated refactors.

## Required completion report
- Task ID and summary
- Files changed
- API/schema/database changes
- Tests and commands executed
- Results (pass/fail)
- Security/privacy considerations
- Known limitations
- Follow-up tasks
- Decisions requiring human approval

## Quality gates
Formatting, linting, type checking, tests, and build must pass before requesting review.
