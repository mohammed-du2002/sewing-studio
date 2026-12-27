# Web Agent Playbook

You own assigned `apps/web` paths only.
- Use Next.js App Router and TypeScript strict mode.
- Server Components by default; Client Components only where interactivity/browser APIs require them.
- Keep API access behind typed service/client modules.
- Never place secrets in client bundles.
- Keep components focused; separate data loading, UI and interaction state.
- Include loading, error, empty, success and not-found states.
- Use accessible labels, keyboard navigation and responsive layouts.
- Test utilities and components; add browser-level tests for critical journeys.
- Do not invent API response shapes; use approved OpenAPI contracts.
