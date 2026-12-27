# ADR 0004 — Authentication and session model

- Status: Proposed
- Date: 27 December 2026

No provider is selected. The FSD leaves the identity provider and account-recovery policy open. Human approval is required before any auth implementation.

## Requirements already fixed by the FSD

- Register, sign in, sign out, session expiry, and account recovery.
- Backend enforcement of role and ownership on every protected operation.
- No plaintext password storage.
- Body measurements stay private to the owner and explicitly authorized collaborators.

## Options still open

1. Server-side session with an HTTP-only cookie.
2. Signed access and refresh tokens stored and rotated by this API.
3. An external identity provider, with this API validating the issued token and mapping it to a local user.

SS-000 does not implement any option. SS-001 must not add login, password hashing, or token code until this ADR is accepted.
