---
name: nextjs-development
description: Build Next.js App Router applications with correct server and client component boundaries, data fetching, caching and revalidation, server actions and route handlers, metadata, and deployment behavior, with version notes for Next.js 14 to 16. Use for any Next.js routing, rendering, caching, proxy/middleware, or server-side work. Don't use for framework-independent React questions (use react-development).
license: MIT
---

# Next.js Development

Next.js is the detailed baseline framework in this guide. Its defaults around caching and request APIs have changed between major versions, so **check the installed version first** and confirm behavior in the matching documentation.

Reviewed against Next.js 16.5 (December 2026).

## When to use

- Routing, layouts, and file conventions in the App Router.
- Deciding what renders on the server versus the client.
- Data fetching, caching, revalidation, server actions, route handlers, and proxy/middleware.
- Metadata, images, fonts, and deployment configuration.

## When not to use

- React behavior independent of Next.js (effects, state, hooks): `react-development`.
- Pages Router-only projects: the principles apply, but the APIs differ; follow the project's existing Pages Router conventions and the Pages Router docs.

## Workflow

1. **Check the version and config:** `next` in `package.json`, `next.config.*` (for example `cacheComponents`, `experimental` flags), the router in use (`app/` or `pages/`), and whether a `proxy.ts` or `middleware.ts` exists.
2. **Plan the route:** segments and layouts, which parts are static, dynamic, or personalized, and the loading, error, and not-found UI.
3. **Keep components on the server by default.** Add `'use client'` only at the smallest boundary that needs state, effects, event handlers, or browser APIs. Pass server-rendered content into client components as `children` rather than importing server code into them.
4. **Fetch data on the server** in server components, close to where it is used, in parallel where independent. Put data access and authorization in a server-only data access layer.
5. **Choose caching deliberately** per data source using the rules for your version in the [App Router reference](references/app-router-reference.md).
6. **Implement mutations** with server actions or route handlers: validate input, authenticate, authorize, mutate, then revalidate or update affected caches.
7. **Add metadata** with the Metadata API (`metadata` or `generateMetadata`) for each public route.
8. **Verify** with `next build` (read the route output to confirm static versus dynamic), then `next start` to test production behavior; development mode does not reflect production caching.

## Rules

- `'use client'` marks a boundary: everything imported into that file becomes client code. Keep the boundary low.
- Never import server-only modules (database clients, secrets) into client components; protect them with `import 'server-only'`.
- Props passed from server to client components are serialized and visible to the user. Pass only what the UI needs.
- **Server actions and route handlers are public HTTP endpoints.** Authenticate and authorize inside every one, and validate input with a schema. Do not rely on the UI or proxy/middleware alone.
- Proxy (middleware in Next.js 15 and earlier) is for redirects, rewrites, headers, and optimistic auth checks; do the authoritative permission check where the data is read or written.
- Use `notFound()` and `redirect()` from `next/navigation` instead of rendering fallback UI with a 200 status.
- `error.tsx` must be a client component; add `global-error.tsx` for root layout errors.
- Use `next/image` for images (with `sizes` for responsive images and `priority` or `preload` for the LCP image as the version supports), `next/font` for fonts, and `next/link` for internal navigation.
- Only `NEXT_PUBLIC_` variables reach the browser, and they are inlined at build time.
- Avoid request waterfalls: start independent fetches together (`Promise.all`) and stream slow sections behind `Suspense`.

## Quality gates

- `next build` succeeds; the route summary shows static versus dynamic rendering as intended.
- Client boundaries are as low as practical; no server-only module reaches a client bundle.
- Every server action and route handler authenticates, authorizes, and validates.
- Every mutation revalidates or updates the data it changes.
- Each public route has metadata; missing resources return 404.
- Loading and error UI exist for routes with slow or failing data.

## References

- [App Router reference](references/app-router-reference.md): file conventions, caching by version, server actions, and proxy.
- [Quality checklist](references/quality-checklist.md)

Framework APIs change. Confirm version-specific behavior in the official Next.js documentation (nextjs.org/docs) for the installed version.
