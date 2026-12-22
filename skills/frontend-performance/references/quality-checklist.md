# Performance — Quality Checklist

- [ ] The user-visible problem and its metric are identified (or this is a new data-heavy feature).
- [ ] Baseline measured under stated, reproducible conditions.
- [ ] Dominant cause identified before optimizing.
- [ ] LCP element identified, in initial HTML, not lazy-loaded, prioritized.
- [ ] Images sized, responsive, compressed, and lazy below the fold.
- [ ] Fonts limited and configured to minimize blocking and shift.
- [ ] Space reserved for late-loading content; no unexplained layout shift.
- [ ] Bundle impact of new dependencies checked with an analyzer.
- [ ] Heavy, rarely used code loaded on demand.
- [ ] Large lists paginated or virtualized.
- [ ] Search/filter requests debounced and stale requests cancelled.
- [ ] Event handlers do not block the main thread for long.
- [ ] Memoization and caching justified by measurement or identity needs.
- [ ] After-measurement recorded alongside the baseline.
