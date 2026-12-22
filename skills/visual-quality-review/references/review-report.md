# Review Report Template

```markdown
## Visual quality review: <screen or feature>

**Build / URL:** <commit, branch, or environment>
**Reviewed:** <date>, <browser and version>

### Coverage
| State | 360 px | 768 px | 1440 px |
|---|---|---|---|
| Ideal | ✓ | ✓ | ✓ |
| Loading | ✓ | — | ✓ |
| Empty | ✓ | ✓ | ✓ |
| Error | ✓ | — | — |

Also checked: dark theme ✓, 200% zoom ✓, reduced motion ✗ (not supported by app), keyboard ✓
Not checked: <states or viewports and why>

### Defects
| # | Severity | Location / state / viewport | Problem | Impact | Fix |
|---|---|---|---|---|---|
| 1 | Major | Invoice list / error / 360 px | Retry button below the fold, error text clipped | User cannot see how to recover | Move retry next to message; allow text to wrap |
| 2 | Minor | Header / all / all | Avatar 32 px, other icons 20 px, misaligned baseline | Looks unfinished | Use 28 px avatar and center-align header items |

### Summary
<overall assessment, blockers remaining, and whether it is ready>
```

Write problems as observable facts and fixes as specific changes tied to tokens or components where possible.
