---
name: frontend-performance
description: Measure, diagnose, and improve frontend performance against Core Web Vitals (LCP, INP, CLS), bundle size, rendering cost, and large-list handling. Use when a page is slow, a bundle grows, interactions lag, layout shifts, or when building data-heavy or performance-sensitive UI. Don't use for speculative micro-optimization without a measured problem.
license: MIT
---

# Frontend Performance

Performance work starts with a measurement and ends with a re-measurement. Optimizing without a baseline is guessing, and guesses often add complexity without benefit.

## When to use

- Users or monitoring report slowness, jank, or layout shift.
- A change adds significant JavaScript, images, fonts, or data volume.
- Building lists, tables, feeds, maps, editors, or other data-heavy UI.

## When not to use

- Adding memoization, caching, or code splitting "just in case". Measure first.

## Targets

Assess at the 75th percentile of real users, on mobile and desktop separately.

| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| Largest Contentful Paint (LCP) | ≤ 2.5 s | ≤ 4.0 s | > 4.0 s |
| Interaction to Next Paint (INP) | ≤ 200 ms | ≤ 500 ms | > 500 ms |
| Cumulative Layout Shift (CLS) | ≤ 0.1 | ≤ 0.25 | > 0.25 |

Projects may set stricter budgets (for example, initial JavaScript per route). Use the project's budgets when they exist.

## Workflow

1. **Identify the user-visible problem.** Which page, which interaction, which device class. Field data (RUM, CrUX, analytics) beats lab data for prioritizing; lab data (Lighthouse, DevTools Performance panel, WebPageTest) is for diagnosing.
2. **Baseline.** Record the metric under reproducible conditions (throttled CPU and network for lab runs) before changing anything.
3. **Diagnose the cause** with the [diagnosis playbook](references/diagnosis-playbook.md). Find the dominant cost; do not fix five small things while one large thing remains.
4. **Apply the smallest fix that addresses the cause.**
5. **Re-measure** under the same conditions and report before/after numbers.
6. **Guard against regression** with a budget or check in CI if the project has the tooling.

## High-value defaults

These are almost always right, so apply them without a dedicated measurement:

- Images: correct intrinsic `width`/`height` or `aspect-ratio`, responsive `srcset`/`sizes`, modern formats, `loading="lazy"` below the fold, and **never** lazy-load the LCP image (give it `fetchpriority="high"`). Use the framework's image component where one exists.
- Fonts: limit families and weights, use `font-display: swap` or `optional`, self-host or preconnect, and use metric-compatible fallbacks to limit shift.
- Reserve space for anything that loads late (ads, embeds, images, async content).
- Keep client JavaScript to what the route needs: render static content on the server, load heavy, rarely used components on demand, and check what a new dependency adds before installing it.
- Lists: paginate or virtualize genuinely large collections (hundreds of complex rows or more); do not render thousands of DOM nodes.
- Search and filter input: debounce network requests (often 250–500 ms, tuned to the interaction) and cancel stale requests. See `frontend-state-management` for the full pattern.
- Do not block the main thread for more than about 50 ms in event handlers; yield, defer non-urgent work, or move it to a worker.

## Things to avoid

- Memoizing everything. Memoize when profiling shows wasted renders or when referential stability is required.
- Caching without an invalidation story.
- Replacing a library for size without measuring its actual contribution to the bundle.
- Animating layout properties (`width`, `height`, `top`, `left`) when `transform` and `opacity` would do.

## Quality gates

- A baseline and an after-measurement exist for any change made in the name of performance.
- The LCP element is identified and not lazy-loaded.
- Layout shift from the change is zero or explained.
- Bundle impact of new dependencies is known.
- Large collections are paginated or virtualized.

## References

- [Diagnosis playbook](references/diagnosis-playbook.md): causes and fixes per metric, and tooling.
- [Quality checklist](references/quality-checklist.md)
