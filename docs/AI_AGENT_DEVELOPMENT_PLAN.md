# Sewing Studio — AI-Agent Development Plan
**Version:** 1.0  
**Date:** 15 December 2026  
**Product:** Sewing Studio  
**Platforms:** Web + Android + iOS  
**Audience:** Hobby sewists + professional tailors  
**Initial domain:** Women's garments  
**Pattern method:** Parametric drafting

## 1. Mission and delivery model

Build Sewing Studio as a **modular monolith with a shared API**, not as microservices at the start. Deliver one vertical slice at a time: database/API contract → backend implementation → web integration → tests → review → merge. Mobile can follow the stable API contract and reuse the same domain behavior.

AI agents are contributors, not autonomous owners of product decisions. A human product owner approves scope, architecture changes, security-sensitive decisions, and all pattern-drafting methodology.

## 2. Locked technology baseline

| Layer | Selected technology | Architectural direction |
|---|---|---|
| Web | Next.js App Router + TypeScript | Feature-oriented folders; Server Components by default; Client Components only for interactivity |
| Mobile | Flutter + Dart | Feature-first MVVM; Views, ViewModels, Repositories, Services |
| Backend | Python + FastAPI + Pydantic | Modular monolith; one APIRouter per business module; service/domain/repository separation |
| Database | PostgreSQL | Relational source of truth |
| ORM / migrations | SQLAlchemy 2.x + Alembic | Explicit transaction boundaries; reviewed migrations |
| API | REST + OpenAPI | `/api/v1`; generated/validated client contracts where practical |
| Geometry | Domain-owned Python geometry model; SVG serialization | Millimetres internally; deterministic and versioned |
| Runtime | Docker Compose for local development | API, PostgreSQL; add Redis/object storage only when needed |
| Testing | pytest; web unit/component/e2e tooling; Flutter unit/widget/integration tests | Test at module boundaries and end-to-end critical journeys |

**Decision rule:** Do not upgrade or replace a framework/package simply because an agent prefers it. Propose the change with a short ADR, trade-offs, migration impact, and approval request.

## 3. Repository layout

```text
sewing-studio/
  apps/
    web/                  # Next.js
    mobile/               # Flutter
  backend/
    app/
      core/               # settings, logging, security, shared dependencies
      modules/
        identity/
        users/
        measurements/
        catalogue/
        projects/
        patterns/
        exports/
        administration/
      pattern_engine/     # geometry primitives and drafting algorithms
    migrations/           # Alembic
    tests/
  packages/
    api-contracts/        # OpenAPI snapshots, shared schemas/examples
    design-tokens/        # optional shared design tokens
  docs/
    product/
    architecture/
    adr/
    api/
    agent-playbooks/
  infra/
    docker/
    ci/
  .github/
    workflows/
  AGENTS.md
  README.md
```

A module owns its routes, schemas, application services, domain rules, repository interface/implementation, and tests. Cross-module access must use explicit public interfaces, not imports of another module's internal files.

## 4. Agent operating model

### Roles

1. **Orchestrator / Tech Lead Agent** — breaks work into tasks, checks dependencies, assigns agents, resolves integration order, and maintains the plan. It does not casually rewrite module code.
2. **Product / Requirements Agent** — turns the FSD into user stories, acceptance criteria, edge cases, and traceability.
3. **Backend Agent** — implements FastAPI modules and API contracts.
4. **Database Agent** — designs entities, constraints, indexes, and Alembic migrations. Coordinates with backend before changing schemas.
5. **Web Agent** — implements Next.js routes, feature UI, accessibility, and API integration.
6. **Mobile Agent** — implements Flutter screens and data flow using MVVM/repositories/services.
7. **Pattern-Domain Agent** — owns geometry primitives and drafting engine implementation, but cannot invent or approve garment formulas.
8. **QA Agent** — creates test strategy, unit/integration/e2e tests, fixtures, and regression checks.
9. **Security / Code Review Agent** — reviews authorization, privacy, dependency risk, secrets, migrations, and code quality.

### Parallelism rules

- Parallelize only tasks with stable contracts and disjoint file ownership.
- Backend and frontend may work in parallel after the OpenAPI contract is approved.
- Database migrations have one designated owner per task; no two agents edit the same migration concurrently.
- Pattern formulas require human specialist approval before implementation.
- The orchestrator assigns file/path ownership for every task.
- Agents must not commit directly to `main`; use task branches and pull requests.

## 5. Mandatory workflow for every module

1. **Prepare:** Read `AGENTS.md`, FSD, relevant ADRs, and current module code.
2. **Specify:** Write a short module design: scope, user stories, API, data model, permissions, errors, dependencies, and acceptance criteria.
3. **Contract:** Agree request/response schemas and ownership boundaries before parallel implementation.
4. **Implement:** Work only in assigned paths; follow framework conventions.
5. **Test:** Unit tests, integration tests, authorization tests, and relevant UI tests.
6. **Self-review:** Run formatter, linter, type checker, tests, and build. Inspect diff for unrelated changes.
7. **Review:** QA and security/reviewer agents inspect against acceptance criteria.
8. **Integrate:** Merge only after CI passes and API/schema compatibility is checked.
9. **Document:** Update OpenAPI, README, ADRs, changelog, and module status.
10. **Close:** Report changed files, commands run, test results, known limitations, and follow-up tasks.

## 6. Global engineering rules

- Type hints and strict validation at external boundaries.
- No business logic in route handlers or UI widgets/components.
- No direct database access from route handlers or UI.
- No circular module dependencies.
- No hidden cross-module imports; use public interfaces.
- No hard-coded secrets, tokens, URLs, or environment-specific values.
- No raw body measurements in logs, telemetry, analytics, or error messages.
- All user-owned data access must enforce ownership server-side.
- All geometry uses millimetres and finite numeric values.
- Pattern generation must be deterministic for identical inputs and versions.
- Published template versions and generated project versions are immutable.
- Every database change uses an Alembic migration; never modify production schema manually.
- Avoid premature abstractions, microservices, event buses, and generic frameworks.
- Do not add dependencies without explaining why they are needed.
- No fake implementation presented as production-ready. Mark mocks, stubs, demo geometry, and TODOs clearly.

## 7. Framework-specific best practices

### Next.js / TypeScript
- Use App Router and the framework's documented file conventions.
- Server Components by default; use Client Components only for browser APIs, state, event handlers, or interactive canvas/editor behavior.
- Keep secrets and privileged data access server-side; validate authorization on the backend regardless of UI state.
- Use feature-oriented structure; keep components focused and typed.
- Use loading, error, empty, and not-found states.
- Avoid unnecessary client-side fetching when server rendering or a server-side data boundary is more appropriate.
- Add component/unit tests and browser-level tests for critical user journeys.
- Follow current official Next.js guidance: https://nextjs.org/docs/app

### FastAPI / Pydantic
- Use `APIRouter` per module and include routers from a small application entry point.
- Keep route handlers thin: parse/validate, call application service, map result to HTTP response.
- Use Pydantic request/response models; do not expose ORM objects directly.
- Centralize settings, dependencies, exception mapping, and security dependencies.
- Use dependency injection for database sessions and current user.
- Keep synchronous/async I/O consistent; do not block the event loop.
- Add API tests with dependency overrides and isolated test database.
- Follow official larger-application guidance: https://fastapi.tiangolo.com/tutorial/bigger-applications/

### SQLAlchemy / Alembic / PostgreSQL
- Use SQLAlchemy 2.x typed mappings and explicit `select()` patterns.
- Scope one Session to one request/unit of work; AsyncSession is not shared across concurrent tasks.
- Make transaction boundaries explicit and short.
- Keep persistence concerns in repositories; keep business rules out of ORM model hooks.
- Use foreign keys, unique/check constraints, indexes, and appropriate deletion policies.
- Review Alembic autogenerated migrations manually; test upgrade and downgrade paths.
- Never edit an already-applied migration; create a new migration.
- Follow SQLAlchemy session guidance: https://docs.sqlalchemy.org/en/20/orm/session_basics.html

### Flutter / Dart
- Use feature-first structure with UI and data layers.
- Follow MVVM: Views render state; ViewModels handle UI logic; Repositories are sources of truth; Services wrap APIs/platform data sources.
- Use immutable models and unidirectional data flow.
- Use dependency injection; use `go_router` unless a justified exception exists.
- Keep business logic out of widgets.
- Unit-test services, repositories, and ViewModels; widget-test views; integration-test important journeys.
- Follow Flutter architecture guidance: https://docs.flutter.dev/app-architecture/recommendations

### Pattern engine
- Treat pattern geometry as domain data, not pixels.
- Keep measurement normalization, drafting rules, geometry primitives, validation, and serialization separate.
- Store method/template/engine versions and normalized input snapshots.
- Distinguish body measurements from wearing/design ease.
- Keep stitching line, cut line, seam allowance, grainline, notches, darts, and labels semantic.
- Add invariant/property tests for finite coordinates, path closure, continuity, and valid offsets.
- Do not claim fit accuracy until a qualified pattern specialist approves the method and toile tests validate it.

## 8. Module roadmap and dependency order

| Order | Module / milestone | Primary agent | Parallel work allowed | Exit gate |
|---|---|---|---|---|
| 0 | Repository audit, AGENTS.md, CI, Docker, lint/test skeleton | Orchestrator + DevOps | Docs/requirements review | Clean local setup and CI |
| 1 | API contracts, error model, auth approach, DB conventions | Architect + Backend + DB | Web/mobile shell setup | Approved contracts and ADRs |
| 2 | Identity, user profile, roles and authorization | Backend + Security | Web auth shell; mobile auth shell | Auth/ownership tests pass |
| 3 | Measurement profiles and unit conversion | Backend + DB | Web measurement screens; mobile screens after contract | CRUD + conversion + validation tests |
| 4 | Pattern catalogue and template metadata | Backend + Web | Mobile catalogue UI | Search/detail endpoints and UI |
| 5 | Pattern document schema and geometry primitives | Pattern Agent + QA | Workspace UI shell | Geometry invariants and schema tests |
| 6 | First approved women's Basic Bodice engine | Pattern Agent + Specialist + QA | Preview UI against fixture data | Specialist approval + toile validation |
| 7 | Pattern preview/workspace | Web Agent | Mobile read-only preview | Accurate vector rendering |
| 8 | Projects and immutable versions | Backend + DB | Web/mobile project screens | Versioning and ownership tests |
| 9 | SVG/PDF export and tiled printing | Backend + Pattern + QA | Export UI | 100 mm calibration print verified |
| 10 | Manual vector editing | Pattern + Web | Mobile limited tools discovery | Undo/redo, constraints, versioning |
| 11 | Admin template management | Backend + Web | QA automation | Draft/publish/review workflow |
| 12 | Flutter production workflows | Mobile | API regression testing | Android/iOS critical journeys pass |
| 13 | Hardening and release | QA + Security + DevOps | Performance/accessibility | Release checklist signed off |

**Important sequencing adjustment:** Flutter project setup can begin early, but feature implementation should consume stable API contracts. The first complete vertical slice should be Web + API + DB for measurement profiles, then repeat the pattern on mobile.

## 9. First 2-week execution plan

### Day 1–2: Baseline
- Inspect the existing starter repository and FSD.
- Create a clean Git repository and branch protection.
- Create root `AGENTS.md` and module-specific instructions.
- Set up Docker Compose for API + PostgreSQL.
- Add formatter, linter, type checker, pytest, and CI.
- Agree API error envelope, pagination, IDs, timestamps, and auth strategy.

### Day 3–5: Backend foundation
- Create FastAPI application structure by modules.
- Add configuration from environment variables.
- Add database engine/session lifecycle and health/readiness checks.
- Add SQLAlchemy base, Alembic and first migration.
- Add test database fixtures and API smoke tests.

### Day 6–8: Measurement module
- Approve measurement keys and definitions with pattern specialist.
- Implement measurement profile CRUD and validation.
- Implement unit conversion (mm/cm/in) with tests.
- Publish OpenAPI contract.
- Implement web measurement profile screens against the contract.

### Day 9–10: Integration
- Add authorization and ownership tests.
- Run API integration and web component/e2e tests.
- Fix defects, update docs, review migration.
- Demo a user creating and saving a measurement profile.

## 10. Definition of Ready (DoR)

A task is ready for an agent only when it has:
- Task ID and clear outcome.
- Scope and explicit non-goals.
- Assigned owner agent and allowed file paths.
- Inputs/dependencies and approved API/data contract.
- Acceptance criteria and required tests.
- Relevant FSD/ADR references.
- No unresolved product decision that changes the implementation.

## 11. Definition of Done (DoD)

A task is done only when:
- Acceptance criteria are met.
- Formatting, linting, type checking, tests, and build pass.
- Security and ownership behavior is tested where relevant.
- No unrelated files or dependencies were changed.
- API/schema/docs are updated.
- Reviewer approval is recorded.
- Known limitations and follow-up work are reported.

## 12. AI agent task prompt template

Use this template for each assignment:

> You are the **[ROLE]** agent working on Sewing Studio. Read root `AGENTS.md`, the FSD, relevant ADRs, and the module specification before coding.  
> **Task:** [single outcome]  
> **Scope:** [included behavior]  
> **Out of scope:** [explicit exclusions]  
> **Allowed paths:** [exact directories/files]  
> **Contracts:** [OpenAPI/schema/database interfaces]  
> **Acceptance criteria:** [observable conditions]  
> **Required tests:** [unit/integration/e2e/security]  
> **Framework rules:** follow the official framework guidance recorded in `docs/agent-playbooks/`.  
> Do not change shared contracts or another module's internals without approval. Do not invent business rules or pattern formulas. Do not add dependencies without justification. Run the relevant checks and report changed files, commands, results, limitations, and any decisions requiring human approval. Do not merge to main.

## 13. First tasks to assign now

### Task SS-000 — Repository and engineering baseline
**Owner:** Orchestrator / DevOps Agent  
**Deliverables:** repository audit, final folder structure, root `AGENTS.md`, Docker Compose, environment example, CI pipeline, lint/test commands, architecture decision log.  
**Do not:** implement product features or rewrite the pattern engine.

### Task SS-001 — Backend foundation
**Owner:** Backend Agent  
**Depends on:** SS-000 folder and tooling approval.  
**Deliverables:** modular FastAPI app, settings, logging, exception handling, health/readiness, SQLAlchemy session dependency, Alembic setup, API smoke tests.  
**Do not:** implement authentication or product CRUD yet.

### Task SS-002 — Database foundation
**Owner:** Database Agent  
**Depends on:** approved entity naming and database conventions.  
**Deliverables:** PostgreSQL conventions, SQLAlchemy base, migration workflow, test database fixtures, initial migration only for shared infrastructure if needed.  
**Do not:** independently invent the full domain schema.

### Task SS-003 — Product stories and contracts
**Owner:** Product/Requirements Agent  
**Deliverables:** measurement-profile user stories, OpenAPI draft, validation rules requiring specialist input, acceptance test matrix.  
**Do not:** make unapproved drafting-method decisions.

### Task SS-004 — Web shell
**Owner:** Web Agent  
**Depends on:** approved web folder and design tokens.  
**Deliverables:** Next.js App Router shell, typed API client boundary, navigation/layout, loading/error states, lint/test setup.  
**Do not:** hard-code mock data as if it were production API behavior.

### Task SS-005 — Flutter shell
**Owner:** Mobile Agent  
**Depends on:** approved app structure and API contract conventions.  
**Deliverables:** Flutter app shell, feature-first MVVM structure, router, DI, API service/repository pattern, lint/test setup.  
**Do not:** implement business logic in widgets or duplicate backend drafting rules.

## 14. Human approval gates

Human approval is mandatory for:
- Authentication provider and token/session model.
- Database schema changes affecting multiple modules.
- API contract breaking changes.
- New paid/third-party dependencies and licenses.
- Measurement definitions and drafting formulas.
- Pattern engine output claimed to be production-ready.
- Privacy, retention, payment, and marketplace decisions.
- Production deployment and release.

## 15. Official framework references

- Next.js App Router: https://nextjs.org/docs/app
- Next.js Server and Client Components: https://nextjs.org/docs/app/getting-started/server-and-client-components
- FastAPI bigger applications: https://fastapi.tiangolo.com/tutorial/bigger-applications/
- Flutter architecture recommendations: https://docs.flutter.dev/app-architecture/recommendations
- Flutter architecture guide: https://docs.flutter.dev/app-architecture/guide
- SQLAlchemy 2.x session basics: https://docs.sqlalchemy.org/en/20/orm/session_basics.html

Use the official documentation matching the pinned framework version at implementation time. Agents must not rely solely on model memory for rapidly changing framework APIs.
