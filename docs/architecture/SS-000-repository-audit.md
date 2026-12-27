# SS-000 repository audit

- Date: 27 December 2026
- Scope: engineering baseline only

## What was already in the handoff pack

- `AGENTS.md`
- `docs/AI_AGENT_DEVELOPMENT_PLAN.md`
- `docs/Sewing_Studio_FSD_v1.0.docx` (draft baseline)
- `docs/Sewing_Studio_AI_Agent_Development_Plan_v1.0.docx`
- Playbooks in `standards/` for backend, database, mobile, pattern engine, QA, and web
- Empty `.cursor` and `.claude` directories
- No git repository, application code, Compose file, environment example, CI, or ADR log

## What SS-000 adds

- Folder layout from the development plan, with product modules left as placeholders
- Root `README.md`, `.gitignore`, `.env.example`, and `compose.yaml`
- FastAPI process limited to `GET /health`
- Ruff, mypy, pytest, and GitHub Actions CI
- ADR 0001 and 0002 recorded as already accepted by the plan
- ADR 0003 and 0004 were accepted on 27 December 2026. ADR 0004 selects signed access and refresh tokens issued, stored, and rotated by this API.

## Explicitly not done

- Product features, measurement definitions, and drafting formulas
- SQLAlchemy models, Alembic revisions, and database schema
- Authentication
- Next.js and Flutter application code
- Branch protection, which needs a remote repository

## Local verification on 27 December 2026

Commands from `backend/` after `pip install -e "./backend[dev]"`:

- `ruff check app tests` passed
- `ruff format --check app tests` passed
- `mypy` passed
- `pytest` passed: 3 tests, on Python 3.14.4

`docker compose config` succeeded. The API image was not built and the stack was not started: the Docker CLI is installed, and no Docker daemon socket is available in this environment. CI is written for Python 3.12 and has not run here.

The API does not connect to the database yet.
