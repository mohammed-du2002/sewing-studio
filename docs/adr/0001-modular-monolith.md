# ADR 0001 — Modular monolith

- Status: Accepted by `docs/AI_AGENT_DEVELOPMENT_PLAN.md`
- Date: 15 December 2026

## Decision

Sewing Studio starts as one backend process with module boundaries, one PostgreSQL database, and a shared REST API. Web and mobile are separate clients of that API.

## Consequences

- Cross-module calls use a module's public interface.
- One agent owns a migration at a time.
- Splitting a module into a separate service requires a new ADR and human approval.
