---
name: frontend-security
description: Apply secure practices at the browser and client/server boundary, covering authentication, authorization, XSS, CSRF, secrets, uploads, redirects, third-party scripts, and sensitive data. Use when handling auth, user-generated or rich content, file uploads, tokens, server actions or API routes, or doing a security review. Don't use as a substitute for backend threat modeling.
license: MIT
---

# Frontend Security

The browser is controlled by the user. Anything the client sends can be forged, and anything shipped to the client can be read. Frontend security means not trusting the client, not leaking through it, and not letting attackers run code in it.

## When to use

- Authentication, sessions, roles, or permission-dependent UI.
- Rendering user-generated, rich, or third-party content.
- File uploads, redirects, `postMessage`, embeds, or third-party scripts.
- Server-side code in a frontend framework (server actions, route handlers, server routes, load functions).
- Reviewing code for security.

## When not to use

- Backend-only infrastructure, database, or network hardening. This skill covers where the frontend meets those systems.

## Workflow

1. **Map trust boundaries.** List the inputs (forms, URL parameters, headers, cookies, storage, `postMessage`, third-party APIs) and the sensitive assets (tokens, personal data, privileged operations).
2. **Find every protected operation** and confirm the server checks authentication *and* authorization for it, on every request. Framework server functions (server actions, route handlers, remote functions) are public HTTP endpoints.
3. **Check output paths for injection.** Search for raw HTML sinks (see [threats and mitigations](references/threats-and-mitigations.md)) and confirm each one renders sanitized content.
4. **Check what reaches the client:** environment variables, serialized props or page data, source maps, error messages, logs.
5. **Check navigation and messaging:** redirects, `target="_blank"` links, `postMessage` origins, iframes.
6. **Review dependencies and third-party scripts** for need, maintenance, and integrity.
7. **Verify** by attempting the abuse case (call the endpoint without the role, submit a script payload, tamper with a parameter), not just by reading code.

## Rules

- **Authorization is a server decision.** Hiding a button is UX, not security. Route guards, middleware, and client checks improve navigation; the data and mutation layer must enforce access too.
- **Validate on the server** with a schema at every entry point. Client validation is for feedback.
- **Never ship secrets.** Only variables explicitly marked public by the framework (for example `NEXT_PUBLIC_`, `VITE_`, `NUXT_PUBLIC_`, `PUBLIC_`) reach the browser; treat them as public. API keys with privileges stay on the server.
- **Escape by default.** Use the framework's normal text rendering. Raw HTML rendering requires sanitized input (for example DOMPurify) and a reason.
- **Session tokens** belong in `HttpOnly`, `Secure`, `SameSite` cookies where the architecture allows. Tokens in `localStorage` are readable by any injected script.
- **CSRF:** cookie-authenticated state-changing requests need protection (`SameSite` cookies plus framework CSRF protection or origin checks). Never change state on `GET`.
- **Redirects** after login or from parameters go only to allowlisted or same-origin relative paths.
- **Uploads** are validated on the server for type (by content, not just extension), size, and count, stored outside the web root or on object storage, and served with safe content types.
- **Do not log** tokens, passwords, full payment data, or personal data in the browser console, analytics, or error reporting.
- **Errors** shown to users do not reveal stack traces, queries, or internal identifiers.
- **Set security headers** where the project controls them: Content-Security-Policy, `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and frame protection (`frame-ancestors`).

## Quality gates

- Every protected operation has a server-side authorization check, verified by attempting it without permission.
- No unsanitized raw HTML sink renders user-controlled content.
- No secret or privileged credential appears in the client bundle, page data, or logs.
- Redirect targets are validated.
- State-changing cookie-authenticated requests are CSRF-protected.
- New dependencies are maintained and necessary.

## References

- [Threats and mitigations](references/threats-and-mitigations.md): sinks per framework, CSP, tokens, uploads, and third parties.
- [Quality checklist](references/quality-checklist.md)
