# Premium UI/UX — Quality Checklist

## Structure

- [ ] The screen's primary user task and one primary action are clear.
- [ ] Content is ordered by importance with a clear reading path.
- [ ] Real copy and realistic data used; labels and buttons describe outcomes.

## System

- [ ] Spacing, type sizes, radii, shadows, and colors come from tokens.
- [ ] Three or four typographic levels per view; at most two typefaces.
- [ ] Color used by role; one accent; status pairs color with text or icon.
- [ ] Contrast meets 4.5:1 for text and 3:1 for UI boundaries, in every theme.
- [ ] One icon set and stroke width; icons support rather than replace labels.

## Restraint

- [ ] No decorative gradients, glows, glass effects, or nested cards without a reason.
- [ ] Grouping done with space before borders, backgrounds, or shadows.
- [ ] No unnecessary icons, badges, or uppercase micro-labels.

## States and responsiveness

- [ ] Empty, loading, error, long-content, and no-permission states designed.
- [ ] Narrow layout keeps task priority; touch targets are large enough; no hover-only controls.

## Motion and interaction

- [ ] Each animation explains a change or confirms an action.
- [ ] Durations short (about 100–300 ms), easing appropriate, `transform`/`opacity` only.
- [ ] Reduced-motion preference respected.
- [ ] Patterns from [motion patterns](motion-patterns.md) follow their timing, input-parity, and reduced-motion specs.
- [ ] Press, focus, pending, and success feedback present and consistent.
- [ ] Menus and popovers open from their trigger; groups of items stagger briefly on first appearance only.
