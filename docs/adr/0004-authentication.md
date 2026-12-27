# ADR 0004 — Authentication and session model

- Status: Accepted
- Date: 27 December 2026
- Accepted: 27 December 2026

The requirements below are accepted. No identity provider is selected. Choosing option 1, 2, or 3 requires a follow-up ADR before any login, password, or token code is written.

## Requirements already fixed by the FSD

- Register, sign in, sign out, session expiry, and account recovery.
- Backend enforcement of role and ownership on every protected operation.
- No plaintext password storage.
- Body measurements stay private to the owner and explicitly authorized collaborators.

## Options still open

1. Server-side session with an HTTP-only cookie.
2. Signed access and refresh tokens stored and rotated by this API.
3. An external identity provider, with this API validating the issued token and mapping it to a local user.

SS-000 does not implement any option. Later tasks must not add login, password hashing, or token code until a follow-up ADR selects one option.
