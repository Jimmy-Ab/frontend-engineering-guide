# Rendering, Data Fetching, and SEO

Framework-neutral decision rules. Map them onto the framework's own primitives, and check the installed version's documentation for exact APIs and caching defaults.

## Choosing a rendering strategy

Decide per route, not per application.

| Route characteristics | Prefer | Watch for |
|---|---|---|
| Public, content-driven, rarely changes (docs, marketing, blog) | Static generation at build time | Rebuild or revalidation path when content changes |
| Public, changes periodically (catalog, listings) | Static generation with time- or event-based revalidation | Staleness users will notice; on-demand invalidation after writes |
| Personalized or permission-dependent, needs fast first paint | Server rendering per request, streamed where supported | Caching personalized output by mistake; slow upstream blocking the whole page |
| Highly interactive, behind login, SEO irrelevant (editors, dashboards) | Server-rendered shell plus client interactivity, or client rendering | Large client bundles; waterfalls of client fetches |
| Real-time (chat, live data) | Server-rendered initial state, then subscription | Reconnection, ordering, and stale indicators |

Rules:

- Keep the client/server boundary as low in the tree as possible: render static structure on the server and send only the interactive parts to the client.
- Never put secrets or privileged data into anything serialized to the client (props, page data, hydration payloads, inline scripts).
- Hydration must produce the same markup as the server. Values that differ (time, locale, random IDs, `window` checks) need framework-supported handling.

## Data fetching rules

1. **Fetch where the data is needed and as early as possible.** On the server, start independent requests in parallel instead of awaiting them in sequence. On the client, avoid parent-fetches-then-child-fetches waterfalls.
2. **Deduplicate.** Use the framework's or the data library's request deduplication rather than fetching the same resource in several components.
3. **Type and validate the boundary.** Parse untrusted responses (third-party APIs, user-controlled data) with a schema before use; trust internal typed clients only as far as their contract is enforced.
4. **Handle every outcome.** Loading, success with data, success with no data (empty), recoverable error (retry), unrecoverable error (explain plus a way out), unauthorized (sign in or request access), not found.
5. **Cancel or ignore stale requests.** When inputs change faster than responses arrive (typing, filter changes, fast navigation), abort the previous request (`AbortController`) or discard responses that no longer match the current input.
6. **Define freshness deliberately.** For each resource, decide how stale it may be, what invalidates it (time, user write, server event), and what the user sees while it refreshes.
7. **Mutations.** Disable or debounce repeat submission, show pending state, invalidate or update affected cached data after success, and roll back optimistic updates on failure.
8. **Timeouts and retries.** Retry idempotent reads with backoff; do not blindly retry non-idempotent writes.

## SEO essentials

Apply only to routes that should be discoverable. Authenticated app screens normally should not be indexed.

- **Content is in the HTML.** Indexable content must be present in server-rendered or static HTML, not only after client fetches.
- **Unique metadata per route.** A `<title>` (about 50–60 characters, most specific term first) and a meta description (about 150–160 characters) written for the page. Use the framework's metadata API.
- **Canonical URLs.** Set `rel="canonical"` on pages reachable through several URLs (query parameters, trailing slashes, pagination variants).
- **Semantic structure.** One `h1` per page, logical heading order, descriptive link text, `alt` text that describes meaningful images.
- **Crawl control.** `robots.txt` for crawl rules, `noindex` for pages that should stay out of results (search results pages, account screens, staging). Never ship staging without `noindex` or authentication.
- **Sitemaps** for sites with many pages or pages that are poorly linked.
- **Structured data (JSON-LD)** only for content types that search engines support and only describing content visible on the page.
- **Social previews.** Open Graph and Twitter card tags with an absolute image URL of a supported size.
- **Status codes.** Missing content returns 404, moved content 301/308, and errors 5xx. Never return 200 for a "not found" screen.
- **Performance is part of SEO.** Core Web Vitals feed into ranking; see the `frontend-performance` skill.
- **Internationalized sites** use `hreflang` alternates and locale-specific URLs.

## Verification

- View the page source (not the DOM inspector) to confirm indexable content and metadata are in the initial HTML.
- Check response status codes for valid, missing, and redirected URLs.
- Throttle the network and confirm loading states and that no request waterfall dominates.
- Change inputs quickly and confirm stale responses never overwrite newer results.
