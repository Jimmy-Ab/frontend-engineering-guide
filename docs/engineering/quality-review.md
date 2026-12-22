# Frontend Quality Review

Review the implementation across five dimensions.

1. **Functional completeness:** Does it satisfy the agreed requirements and business rules?
2. **Interaction completeness:** Are controls, transitions, keyboard behavior, feedback, and edge cases implemented?
3. **Visual completeness:** Are hierarchy, spacing, typography, responsive states, and content density coherent?
4. **Operational completeness:** Are persistence, permissions, data synchronization, failure recovery, and observability addressed where relevant?
5. **Verification completeness:** Is there evidence from tests and real application behavior?

Score each dimension from 1–5 only when a score helps communicate risk. Explain evidence and gaps; do not use a numerical score to conceal critical failures. A severe security, data-integrity, or accessibility defect can block release regardless of the average score.

For the review procedure in the running app, use the [`visual-quality-review`](../../skills/visual-quality-review/SKILL.md) skill; for release readiness, the [definition of done](../../skills/feature-completeness/references/quality-checklist.md).
