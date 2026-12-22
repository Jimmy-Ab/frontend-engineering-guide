---
name: nuxt-development
description: Build Nuxt applications with correct rendering modes and route rules, SSR-safe data fetching (useFetch, useAsyncData, $fetch), server routes, middleware, runtime config, and SEO, with Nuxt 3 to 4 notes. Use for Nuxt routing, data loading, hydration issues, server API routes, or deployment configuration. Don't use for plain Vue component questions (use vue-development).
license: MIT
---

# Nuxt Development

Nuxt runs your code on the server and the client. Most Nuxt bugs come from treating it as client-only: fetching twice, leaking state between requests, or rendering different markup on each side.

Reviewed against Nuxt 4.7 (December 2026). Check the installed version and whether the project uses the Nuxt 4 directory structure (`app/`).

## When to use

- Pages, layouts, routing, and middleware.
- Data fetching and hydration.
- Server routes (`server/api`), runtime config, and rendering modes.
- SEO metadata and deployment targets.

## When not to use

- Component-level Vue reactivity and contracts: `vue-development`.

## Workflow

1. Check the Nuxt version, `nuxt.config.ts` (`routeRules`, `ssr`, modules, `runtimeConfig`), the directory structure, and the deployment preset.
2. Choose rendering per route with `routeRules`: prerender for static content, SWR/ISR-style caching for periodically changing public pages, SSR for personalized pages, client-only (`ssr: false`) for pages that cannot render on the server.
3. Fetch page data with `useFetch` or `useAsyncData` so it runs once on the server and is transferred to the client. Use `$fetch` for event-driven requests (form submits, button clicks).
4. Implement server routes in `server/api/` with validated input (`readValidatedBody`, `getValidatedQuery`) and authorization in each handler.
5. Put secrets in private `runtimeConfig`, public values under `runtimeConfig.public`, and override with `NUXT_`-prefixed environment variables at runtime.
6. Add metadata with `useSeoMeta`/`useHead` per page.
7. Verify with a production build (`nuxt build` then preview) and check for hydration warnings in the browser console.

## Rules

- **Do not call `useFetch`/`useAsyncData` in event handlers;** they are for setup-time data. Use `$fetch` there, then refresh affected data (`refresh()` or `refreshNuxtData`).
- **Give `useAsyncData` a stable, unique key.** In Nuxt 4, calls with the same key share their data, error, and status refs, so different requests must not reuse a key.
- **Nuxt 4 defaults:** `data` is a shallow ref and defaults to `undefined` (not `null`) before resolving; deep mutation does not trigger updates unless `deep: true`. Check for `undefined` rather than `null`.
- **No module-level mutable state for per-user data.** On the server it is shared across requests and leaks between users. Use `useState` for SSR-safe shared state, or Pinia with the Nuxt module.
- **Hydration must match:** avoid rendering `Date.now()`, random values, or browser-only checks during SSR; use `<ClientOnly>` or `onMounted` for browser-only UI.
- **Route middleware is not security.** It controls navigation; server routes must authorize every request themselves.
- **Server routes are public endpoints:** validate, authenticate, authorize, and return correct status codes via `createError`.
- Handle errors with `error.vue` and `showError`/`createError`; return 404 for missing content.
- Use `@nuxt/image` and `@nuxt/fonts` (or the project's equivalents) for media and fonts.

## Quality gates

- Rendering mode chosen per route and configured in `routeRules`.
- Page data fetched once on the server and hydrated; no duplicate client fetch.
- No per-user state at module scope on the server.
- No hydration mismatch warnings in the console.
- Every server route validates input and authorizes the request.
- Secrets only in private runtime config.
- Production build previewed, not only `nuxt dev`.

## References

- [Quality checklist](references/quality-checklist.md)

Framework APIs change. Confirm version-specific behavior in the official Nuxt documentation (nuxt.com/docs) for the installed version.
