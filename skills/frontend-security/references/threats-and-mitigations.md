# Threats and Mitigations

## Cross-site scripting (XSS)

Frameworks escape text by default. XSS appears where that default is bypassed.

| Framework | Raw HTML sink | Other risky patterns |
|---|---|---|
| React / Next.js | `dangerouslySetInnerHTML` | `href={userValue}` allowing `javascript:` URLs; injecting into inline `<script>` |
| Vue / Nuxt | `v-html` | Dynamic `:href` with user values; compiling user-provided templates |
| Angular | `[innerHTML]` (sanitized by Angular), `bypassSecurityTrust*` (not sanitized) | Disabling the built-in sanitizer |
| Svelte / SvelteKit | `{@html ...}` | Dynamic `href` with user values |
| Plain DOM | `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write` | `eval`, `new Function`, `setTimeout` with strings |

Mitigations:

- Render user content as text. If rich content is required, sanitize it with a maintained sanitizer (DOMPurify or the framework's sanitizer) using an allowlist, or render a safe format (Markdown with HTML disabled).
- Validate URL schemes: allow only `http:`, `https:`, `mailto:` (and app-specific schemes you trust) in user-supplied links.
- Serialize data into pages with the framework's mechanisms, never by string concatenation into `<script>`.
- Use Content-Security-Policy as defense in depth (below).

## Content Security Policy

- Start with a strict policy using nonces or hashes (`script-src 'nonce-…' 'strict-dynamic'`), `object-src 'none'`, `base-uri 'none'`, `frame-ancestors` set to who may embed you.
- Roll out with `Content-Security-Policy-Report-Only` first and collect reports.
- Follow the framework's CSP guidance; frameworks that inject inline scripts need nonce support.
- Avoid `'unsafe-inline'` and `'unsafe-eval'` for scripts.

## Authentication and sessions

- Prefer server-managed sessions in `HttpOnly; Secure; SameSite=Lax` (or `Strict`) cookies.
- If tokens must be held by JavaScript (some third-party auth flows), keep access tokens short-lived and in memory, and keep refresh tokens out of JavaScript-readable storage.
- Rotate the session on login and privilege change; invalidate on logout server-side.
- Show the same error for unknown user and wrong password to avoid account enumeration.
- Rate-limit authentication, password reset, and verification endpoints on the server.

## Authorization

- Check permissions in the data access layer or server handler for every read and write, including server actions and API routes that the UI "never calls".
- Check object-level access (this user can edit *this* invoice), not only role-level access.
- Never accept a user ID, role, price, or ownership field from the client as truth; derive it from the session and the database.

## CSRF

- `SameSite=Lax` cookies block most cross-site form posts but are not sufficient alone for all cases.
- Use the framework's built-in protection where present (many frameworks check `Origin` on server actions/form actions); otherwise use anti-CSRF tokens or verify `Origin`/`Referer` on state-changing requests.
- `GET` requests must never change state.

## Open redirects

- Accept only relative paths that start with a single `/` (reject `//` and `/\`), or check against an allowlist of origins.

## File uploads

- Enforce size and count limits on the server; check type by content (magic bytes), not by extension or client-sent MIME type.
- Store with generated names outside the application's served directory, or on object storage with private access and signed URLs.
- Serve user files from a separate domain or with `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`.
- Strip metadata (for example EXIF location) from images when privacy matters.
- Scan for malware when files are shared with other users.

## Cross-window communication

- `postMessage`: always check `event.origin` against an allowlist and validate the message shape; always pass an explicit `targetOrigin` when sending.
- Links to other sites with `target="_blank"`: modern browsers apply `noopener` by default; add `rel="noopener noreferrer"` when supporting older browsers or to withhold the referrer.
- Iframes for untrusted content use `sandbox` with the minimum permissions.

## Sensitive data in the client

- Anything in the bundle, page data, hydration payload, or source maps is public. Disable or restrict production source maps if they expose sensitive logic or comments.
- Do not store personal or sensitive data in `localStorage`/`sessionStorage` unless necessary; clear it on logout.
- Scrub personal data from analytics events and error reports.

## Dependencies and third-party scripts

- Add dependencies deliberately: check maintenance, download volume, open security advisories, and install scripts.
- Keep a lockfile committed; run the package manager's audit in CI; update regularly.
- Load third-party scripts only from trusted origins; use Subresource Integrity (`integrity`) for static CDN files; give each script an owner and a reason.
