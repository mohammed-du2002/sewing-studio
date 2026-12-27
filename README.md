# Sewing Studio

Modular monolith for web, Android, and iOS pattern workflows. This repository is at the engineering baseline (task SS-000). It does not implement accounts, measurements, catalogue, projects, or pattern drafting.

## Layout

| Path | Owner task | Contents |
|---|---|---|
| `apps/web` | SS-004 | Next.js shell. Empty. |
| `apps/mobile` | SS-005 | Flutter shell. Empty. |
| `backend` | SS-001 | FastAPI process with `GET /health` only. |
| `packages/api-contracts` | SS-003 | OpenAPI snapshots. Empty. |
| `packages/design-tokens` | SS-004 | Shared tokens. Empty. |
| `docs` | — | FSD, plan, ADRs, playbook index. |
| `standards` | — | Agent playbooks. |
| `compose.yaml` | SS-000 | Local API and PostgreSQL. |

## Local API checks

Python 3.12 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e "./backend[dev]"
cd backend
ruff check app tests
ruff format --check app tests
mypy
pytest
```

## Local stack

Copy `.env.example` to `.env`. Values there are for local development only.

```bash
docker compose up --build
```

- API: `http://localhost:8000/health`
- PostgreSQL: `localhost:5432`

The baseline API does not open a database connection. PostgreSQL is started so later tasks have a local database. SQLAlchemy, Alembic, settings, logging, and readiness checks are task SS-001 and SS-002.

## Dependencies added for this baseline

| Package | Necessity | License | Maintenance |
|---|---|---|---|
| FastAPI | HTTP API and OpenAPI for the health check | MIT | FastAPI project, active |
| Uvicorn | ASGI server used by Docker and local runs | BSD-3-Clause | Encode, active |
| pytest | API smoke test | MIT | pytest-dev, active |
| httpx | Transport required by FastAPI `TestClient` | BSD-3-Clause | Encode, active |
| Ruff | Formatter and linter | MIT | Astral, active |
| mypy | Type checker | MIT | python/mypy, active |

PostgreSQL 16 and Python 3.12 container images are infrastructure, not Python libraries.
