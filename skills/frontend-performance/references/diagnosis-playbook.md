# Diagnosis Playbook

## Tools

| Question | Tool |
|---|---|
| How do real users experience it? | Real-user monitoring, Chrome UX Report / PageSpeed Insights field data, the `web-vitals` library |
| Why is this page load slow? | DevTools Performance panel (with CPU and network throttling), Lighthouse, WebPageTest |
| What is in the bundle? | The bundler's analyzer (for example `@next/bundle-analyzer`, `rollup-plugin-visualizer`, `source-map-explorer`) |
| Why is this interaction slow? | DevTools Performance panel interaction track, long-animation-frame entries, the framework's profiler (React DevTools Profiler, Vue DevTools, Angular DevTools) |
| What is shifting? | DevTools Performance panel layout-shift entries, Lighthouse "avoid large layout shifts" |

## LCP (slow main content)

Break LCP into four parts and fix the largest:

1. **Time to first byte** high → slow server, no caching, redirects. Cache or statically render, move work off the request path, use a CDN.
2. **Resource load delay** high (LCP image discovered late) → image set by client JavaScript or CSS background. Put it in the initial HTML, preload it, add `fetchpriority="high"`, remove `loading="lazy"`.
3. **Resource load time** high → image too large. Serve correctly sized, compressed, modern-format images.
4. **Render delay** high → render-blocking CSS or JavaScript, client-side rendering of the main content, web fonts blocking text. Server-render the content, inline critical CSS where the framework supports it, defer non-critical scripts.

## INP (slow interactions)

Each interaction has input delay, processing time, and presentation delay.

- **Input delay** high → main thread busy with other work (hydration, third-party scripts, timers). Reduce or defer that work; break long tasks up.
- **Processing time** high → expensive event handlers or large re-renders. Do less synchronously: update the visible UI first, defer the rest; avoid re-rendering large trees for small changes (narrow state, split components, memoize where profiling shows waste); virtualize long lists.
- **Presentation delay** high → huge DOM, expensive layout or style recalculation. Reduce DOM size, avoid layout thrashing (reading layout after writing styles in a loop), use CSS containment where useful.

## CLS (layout shift)

- Images, video, iframes without dimensions → set `width`/`height` or `aspect-ratio`.
- Content inserted above existing content (banners, async blocks) → reserve space or insert below the viewport.
- Web font swap changing text size → use fallback fonts with adjusted metrics (`size-adjust`, framework font tools).
- Animations of layout properties → animate `transform` instead.
- Skeletons that do not match the final layout's size.

## Bundle size

- Find the largest modules in the analyzer; check whether each is needed on the initial route.
- Import only what you use (named imports from libraries that support tree shaking; avoid whole-library imports for one function).
- Load heavy components (editors, charts, maps) on demand, behind the interaction or visibility that needs them.
- Check for duplicated dependencies (two versions of the same library).
- Audit third-party scripts: each one needs an owner and a reason; load them after the page is interactive where possible.

## Data volume

- Request only the fields and rows the screen needs; paginate on the server.
- Avoid request waterfalls: start independent requests in parallel.
- Compress responses and cache static assets with long-lived, content-hashed URLs.
