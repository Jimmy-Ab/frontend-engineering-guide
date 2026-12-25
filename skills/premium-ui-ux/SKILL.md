---
name: premium-ui-ux
description: Design polished, product-specific interfaces with clear hierarchy, a coherent type and spacing system, restrained color and surfaces, purposeful motion, and responsive layouts. Use when designing, redesigning, or refining screens, layouts, typography, design tokens, micro-interactions, or UX flows. Don't use to review finished UI in the browser (use visual-quality-review) or for behavior completeness (use feature-completeness).
license: MIT
---

# Premium UI/UX

Premium means calm, clear, consistent, and specific to the product. It is achieved with hierarchy, typography, spacing, and restraint, not with gradients, glass effects, or more cards. Every visual decision should help someone understand or act.

## When to use

- Designing or redesigning a screen or flow.
- Creating or adjusting design tokens, type scales, spacing, or color roles.
- Refining interactions, feedback, and micro-interactions.
- A UI "looks generic" or "feels off" and needs direction.

## When not to use

- Checking an implemented UI in the browser across states and viewports: `visual-quality-review`.
- Making sure every state and path exists: `feature-completeness`.
- Accessibility specifics: `frontend-accessibility` (this skill defers to it on contrast, focus, and motion).

## Workflow

1. **Understand the job.** Who uses this screen, how often, on what device, and what is the one thing they most need to do? Frequent-use tools favor density and speed; occasional-use flows favor guidance.
2. **Inventory the system.** Read the existing tokens, components, type scale, and spacing. Extend the system; do not invent a parallel one.
3. **Structure before style.** Order the content by importance and write real copy. Identify one primary action per view; demote everything else.
4. **Lay out with a grid and a spacing scale.** Group related items with proximity, separate groups with space before reaching for borders or cards.
5. **Set typographic hierarchy** with size, weight, and color from the scale, typically three or four levels per screen.
6. **Apply color by role,** not by decoration: neutrals carry most of the UI; one accent signals primary action and selection; semantic colors signal status.
7. **Design every state** at realistic content lengths: empty, loading, error, long text, many items, no permissions.
8. **Add motion and micro-interactions last,** only where they explain a change or confirm an action. For specific patterns (toasts, menus, skeletons, success states, hover effects), use the timing, accessibility, and performance specs in [motion patterns](references/motion-patterns.md).
9. **Adapt responsively** by priority: what does the narrow layout keep, collapse, or move?
10. **Hand off to `visual-quality-review`** to inspect the result in the running app.

## Principles

- **One clear focal point per view.** If everything is emphasized, nothing is.
- **Fewer, stronger elements.** Remove dividers, borders, shadows, icons, and badges that do not help comprehension. Reduce before adding.
- **Consistency is the premium signal.** Same spacing for the same relationship, same radius for the same component type, same icon set and stroke width throughout.
- **Content first.** Real data and copy shape the design; lorem ipsum hides problems.
- **Copy is interface.** Short, specific labels; buttons describe the outcome ("Send invoice", not "Submit"); errors say how to fix.
- **Product identity.** Draw character from the product's domain and audience: typeface choice, accent color, illustration or photography style, tone of voice. Do not copy another brand's look.

## Common failure patterns

Watch for these in generated or rushed UI and remove them unless the product has a reason:

- Purple-to-blue gradients, gradient text, glows, and glassmorphism used as decoration.
- Every section in a rounded card with a shadow; cards nested in cards.
- Emoji or random icons as section decorations; icons on every button.
- Uppercase, widely tracked micro-labels everywhere.
- Centered hero text with generic claims and three feature cards below.
- Uneven spacing, mixed radii, and more than two typefaces.
- Pulsing, bouncing, or looping animation without meaning.
- Low-contrast gray text used for primary content.
- Dashboards full of charts nobody asked for.

## Quality gates

- Each view has one primary action and a clear reading order.
- All spacing, type sizes, radii, and colors come from the token scale (or the change adds a justified token).
- Color is used by role; text and UI contrast meet the accessibility thresholds.
- Realistic content and the important states have been designed, not only the ideal state.
- Motion is purposeful, fast, uses consistent timing tokens, works with keyboard and touch, and is disabled or reduced under `prefers-reduced-motion`.
- The narrow layout preserves task priority.

## References

- [Design foundations](references/design-foundations.md): type, spacing, color, surfaces, motion, and micro-interaction specifics.
- [Motion patterns](references/motion-patterns.md): 20 interaction patterns (tilt, toasts, skeletons, success check, menu morph, and more) with when to use or avoid them, timing, accessibility, reduced motion, and performance.
- [Quality checklist](references/quality-checklist.md)
