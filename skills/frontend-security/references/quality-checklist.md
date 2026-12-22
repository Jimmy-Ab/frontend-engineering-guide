# Security — Quality Checklist

## Boundaries

- [ ] Inputs and sensitive assets listed for the changed area.
- [ ] Every protected read and write authorizes on the server, including object-level access.
- [ ] Server functions (actions, route handlers, server routes) validate input with a schema.
- [ ] Identity, role, ownership, and prices are derived on the server, not trusted from the client.

## Injection

- [ ] No raw HTML sink renders unsanitized user-controlled content.
- [ ] User-supplied URLs restricted to safe schemes.
- [ ] No `eval`, `new Function`, or string-based timers with dynamic input.
- [ ] CSP present or its absence noted as a risk.

## Sessions and requests

- [ ] Session tokens in `HttpOnly; Secure; SameSite` cookies where possible.
- [ ] State-changing requests protected against CSRF; no state change on `GET`.
- [ ] Redirect targets validated.
- [ ] Auth endpoints rate-limited on the server.

## Data exposure

- [ ] No secrets in client-exposed environment variables, bundles, page data, or source maps.
- [ ] No tokens or personal data in console logs, analytics, or error reports.
- [ ] User-facing errors reveal no internals.

## Files and third parties

- [ ] Uploads validated on the server by content, size, and count; stored and served safely.
- [ ] `postMessage` checks origin and message shape.
- [ ] New dependencies and third-party scripts justified, maintained, and audited.

## Verification

- [ ] Attempted the protected operation without permission and confirmed it fails.
- [ ] Submitted a script payload through user-content paths and confirmed it renders inert.
