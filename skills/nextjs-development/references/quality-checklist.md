# Next.js — Quality Checklist

- [ ] Next.js version, router, and caching configuration checked.
- [ ] Server components by default; `'use client'` boundaries as low as practical.
- [ ] Server-only modules guarded with `server-only`; no secrets in client bundles.
- [ ] Only necessary data passed from server to client components.
- [ ] Request APIs (`params`, `searchParams`, `cookies`, `headers`) awaited on 15+.
- [ ] Independent fetches run in parallel; slow sections stream behind `Suspense`.
- [ ] Caching decided per data source and matches the installed version's defaults.
- [ ] Mutations revalidate or update affected paths and tags.
- [ ] Every server action and route handler authenticates, authorizes, and validates.
- [ ] Proxy/middleware used only for coarse gating, redirects, and headers.
- [ ] `loading`, `error`, and `not-found` handled; `notFound()` returns 404.
- [ ] Metadata defined for public routes; `metadataBase` set.
- [ ] `next/image`, `next/font`, and `next/link` used; LCP image prioritized.
- [ ] `next build` route output reviewed; behavior tested with `next start`.
