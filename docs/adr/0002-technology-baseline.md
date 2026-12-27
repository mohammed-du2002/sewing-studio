# ADR 0002 — Technology baseline

- Status: Accepted by `docs/AI_AGENT_DEVELOPMENT_PLAN.md`
- Date: 15 December 2026

## Decision

| Layer | Choice |
|---|---|
| Web | Next.js App Router, TypeScript |
| Mobile | Flutter, Dart, feature-first MVVM |
| Backend | Python, FastAPI, Pydantic |
| Database | PostgreSQL |
| Persistence | SQLAlchemy 2.x, Alembic |
| API | REST, OpenAPI, prefix `/api/v1` for product routes |
| Geometry | Python domain model, millimetres, SVG serialization |
| Local runtime | Docker Compose for the API and PostgreSQL |

## Consequences

Replacing a pinned framework requires a new ADR with trade-offs, migration impact, and human approval. SS-000 does not add SQLAlchemy or Alembic yet; SS-001 and SS-002 do.
