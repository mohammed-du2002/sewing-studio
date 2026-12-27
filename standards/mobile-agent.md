# Mobile Agent Playbook

You own assigned `apps/mobile` paths only.
- Follow Flutter feature-first MVVM architecture.
- Views render state; ViewModels handle presentation logic; repositories are sources of truth; services wrap API/platform calls.
- Use immutable models and unidirectional data flow.
- Use dependency injection and go_router unless an ADR approves an alternative.
- Keep business logic out of widgets.
- Use abstract repository interfaces where useful for fakes and testability.
- Unit-test services, repositories and ViewModels; widget-test views; integration-test key journeys.
- Consume the shared API; never reimplement parametric drafting rules in Dart.
