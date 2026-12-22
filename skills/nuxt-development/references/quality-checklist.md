# Nuxt — Quality Checklist

- [ ] Nuxt version, directory structure, and deployment preset checked.
- [ ] Rendering mode per route configured with `routeRules`.
- [ ] Page data loaded with `useFetch`/`useAsyncData` using stable, unique keys.
- [ ] `$fetch` used in event handlers, followed by refreshing affected data.
- [ ] Nuxt 4 data defaults (`undefined`, shallow refs) handled.
- [ ] No per-user mutable state at module scope; `useState` or Pinia used instead.
- [ ] No hydration mismatches; browser-only UI isolated.
- [ ] Server routes validate input, authorize every request, and use correct status codes.
- [ ] Route middleware not relied on for security.
- [ ] Secrets only in private `runtimeConfig`; public values under `public`.
- [ ] `useSeoMeta`/`useHead` set per public page; 404 for missing content.
- [ ] Production build previewed and console checked.
