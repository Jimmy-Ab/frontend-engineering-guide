# Visual Quality Review — Checklist and Matrix

## Default review matrix

Inspect each changed screen in the cells that apply.

| State ↓ / Viewport → | 360 px | 768 px | 1280–1440 px |
|---|---|---|---|
| Initial / ideal data | | | |
| Loading (throttled) | | | |
| Empty | | | |
| Error | | | |
| Long content and many items | | | |
| Validation errors (forms) | | | |
| Disabled / no permission | | | |
| Success / after action | | | |

Additionally, on at least one viewport: dark theme (if supported), 200% browser zoom, `prefers-reduced-motion: reduce`, and keyboard-only navigation.

## Layout

- [ ] No overflow, horizontal scroll, clipping, or overlapping elements.
- [ ] Alignment to a consistent grid and left edge.
- [ ] No layout shift when data, images, or fonts load.
- [ ] Sticky and fixed elements do not cover content or focus targets.

## Typography

- [ ] Clear hierarchy with three or four levels; sizes from the type scale.
- [ ] Comfortable line length and line height; no orphaned single words in headings where avoidable.
- [ ] Long words, names, and URLs wrap or truncate intentionally (with full text available).
- [ ] Numbers in tables align (tabular figures).

## Spacing and consistency

- [ ] Spacing from the token scale; same relationship, same spacing.
- [ ] Consistent radii, borders, shadows, icon sizes, and stroke widths.
- [ ] Components match the existing design system.

## Color and contrast

- [ ] Text contrast at least 4.5:1 (3:1 large); UI boundaries and focus rings at least 3:1.
- [ ] Status not communicated by color alone.
- [ ] Dark theme checked separately, if present.

## Interaction

- [ ] Hover, press, focus, pending, and disabled states visible and consistent.
- [ ] Focus visible on every interactive element and in a logical order.
- [ ] Animations short, purposeful, and reduced under reduced-motion preference.
- [ ] Touch targets at least 24×24 px (aim for 44×44 on touch-first screens).

## Content

- [ ] Real copy; no placeholder text, lorem ipsum, or fake data in production paths.
- [ ] Empty and error copy explains what happened and what to do next.
- [ ] Images sized correctly, not stretched or blurry.

## Tooling tips

- Use browser DevTools device emulation for viewports, rendering emulation for `prefers-color-scheme` and `prefers-reduced-motion`, and network throttling or request blocking for loading and error states.
- Playwright can capture the matrix repeatably: set the viewport, emulate media, route requests to return errors, and save screenshots.
