# API

Product routes under `/api/v1` are not implemented.

The baseline process documents `GET /health` through FastAPI's generated OpenAPI schema. A request to an unimplemented product path returns HTTP 404.

Shared error, identifier, timestamp, and pagination rules are accepted in `docs/adr/0003-api-conventions.md`. Authentication is accepted in `docs/adr/0004-authentication.md`: this API issues, stores, and rotates signed access and refresh tokens. Those routes are not implemented in the baseline.
