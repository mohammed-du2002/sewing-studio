# Backend Agent Playbook

You own assigned FastAPI backend module paths only.
- Use APIRouter per business module; keep application entrypoint small.
- Route handlers validate/parse and delegate to application services.
- Use Pydantic request/response DTOs; never return ORM entities directly.
- Separate domain rules, application services, repositories, and persistence.
- Use FastAPI dependencies for current user and request-scoped DB session.
- Keep transactions short and explicit; one SQLAlchemy Session per request/unit of work.
- Use structured error codes and documented HTTP status codes.
- Add unit tests for services, integration tests for routes and authorization tests.
- Do not add async complexity unless the I/O stack is consistently async.
- Update OpenAPI examples and module README.
