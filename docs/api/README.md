# API

Product routes under `/api/v1` are not implemented.

The baseline process documents `GET /health` through FastAPI's generated OpenAPI schema. A request to an unimplemented product path returns HTTP 404.

Shared error, identifier, timestamp, and pagination rules are proposed in `docs/adr/0003-api-conventions.md` and are not approved.
