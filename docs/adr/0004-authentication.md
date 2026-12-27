# ADR 0004 — Authentication and session model

- Status: Accepted
- Date: 27 December 2026
- Accepted: 27 December 2026

## Decision

Option 2 is accepted. This API signs and issues access tokens and refresh tokens. It stores the refresh tokens and rotates them. An external identity provider is not used. Browser session cookies are not the session model.

## Requirements already fixed by the FSD

- Register, sign in, sign out, session expiry, and account recovery.
- Backend enforcement of role and ownership on every protected operation.
- No plaintext password storage.
- Body measurements stay private to the owner and explicitly authorized collaborators.

## Accepted behavior

- This API handles registration and sign-in.
- A successful sign-in returns one signed access token and one refresh token.
- Protected routes validate the access token, then enforce role and ownership on the server.
- The refresh token is stored by this API. Using it returns a new access token and a new refresh token. The previous refresh token stops working.
- Sign-out revokes the stored refresh token.
- Rejected options are a server-side browser session cookie and an external identity provider.

## Still fixed in the identity module design

Access-token lifetime, refresh-token lifetime, signing algorithm, and the stored form of the refresh token are chosen in the identity module design before that code is written. This ADR does not add login or token code to the SS-000 baseline.
