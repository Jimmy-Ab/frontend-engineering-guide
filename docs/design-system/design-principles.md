# Design Principles

## Product-specific identity

Every product should have a coherent visual identity that reflects its users, domain, content, and brand. Do not force all products into the same dashboard layout or component aesthetic.

## Premium, human-centered quality

Use the following as quality references, not as a mandate to imitate a brand:
- Strong typographic hierarchy and readable line lengths.
- Consistent spacing and alignment.
- Intentional composition and whitespace.
- Restrained surfaces, borders, shadows, and elevation.
- Clear color roles and accessible contrast.
- Meaningful motion and polished micro-interactions.
- Consistent iconography and visual language.
- Responsive layouts that preserve hierarchy and task efficiency.

## Avoid visual shortcuts

Do not default to:
- Gradients as decoration.
- Glassmorphism without a functional reason.
- Excessive rounded cards and nested containers.
- Arbitrary icon use or emoji as interface icons.
- Random spacing and inconsistent radii.
- Animation that delays or distracts.
- Generic AI-generated dashboard layouts.
- Dense interfaces that hide hierarchy.

## Design workflow

1. Understand users, tasks, content, and constraints.
2. Define information hierarchy and primary actions.
3. Establish tokens and reusable primitives.
4. Design key states, not only the ideal state.
5. Validate at real content lengths and responsive sizes.
6. Check keyboard and screen-reader usability.
7. Inspect the running interface and refine visual inconsistencies.

## Motion

Motion should communicate cause and effect, preserve spatial continuity, and provide feedback. Respect reduced-motion preferences. Avoid animating large areas or blocking critical actions without a reason.

## Implementation detail

Concrete defaults for type scales, spacing, color roles, elevation, motion durations, and micro-interactions are in the `premium-ui-ux` skill's [design foundations](../../skills/premium-ui-ux/references/design-foundations.md). Review procedure and the state-by-viewport matrix are in the [`visual-quality-review`](../../skills/visual-quality-review/SKILL.md) skill.
