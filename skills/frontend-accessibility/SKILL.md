---
name: frontend-accessibility
description: Build and review interfaces that work with keyboards, screen readers, zoom, and reduced motion, targeting WCAG 2.2 AA. Use when implementing or auditing UI, dialogs, menus, forms, navigation, dynamic updates, or fixing accessibility defects. Don't use for general visual design (use premium-ui-ux), though that skill defers to this one on contrast and focus.
license: MIT
---

# Frontend Accessibility

Accessibility is a correctness requirement. The target is WCAG 2.2 level AA unless the project states otherwise. Automated tools find roughly a third of issues; manual keyboard and screen-reader checks are required for the rest.

## When to use

- Building any interactive UI, especially custom widgets (dialogs, menus, tabs, comboboxes, toasts).
- Reviewing or remediating accessibility.
- Implementing dynamic updates, route changes, or focus-sensitive flows.

## When not to use

- Aesthetic decisions with no accessibility impact: `premium-ui-ux`.

## Workflow

1. **Start from semantic HTML.** Use `button`, `a href`, `input`, `select`, `dialog`, `details`, landmarks (`header`, `nav`, `main`, `footer`), and headings in order. Native elements give keyboard support and correct roles for free.
2. **Use an established accessible primitive** (the project's design system, or a library such as Radix, React Aria, Headless UI, Angular CDK, Reka UI, Bits UI) before building a custom widget.
3. **If you must build a custom widget,** follow the matching pattern in [widget patterns](references/patterns.md): role, keyboard model, focus behavior, and states.
4. **Name everything.** Every control has an accessible name (visible label preferred); icons-only buttons have `aria-label`; images have meaningful `alt` or `alt=""` when decorative.
5. **Manage focus deliberately** on open/close of overlays, route changes, and after destructive actions or errors.
6. **Announce changes** that happen without focus moving (saved, results updated, errors) with a polite live region.
7. **Check presentation:** contrast, focus visibility, zoom to 200% and 400% (reflow), text spacing, reduced motion, forced colors.
8. **Verify** with an automated scan, then keyboard only, then a screen reader on at least one platform. Record what was and was not tested.

## Core rules

- No `div` or `span` with click handlers in place of buttons or links. Links navigate; buttons act.
- Do not add ARIA that duplicates or contradicts native semantics. No ARIA is better than wrong ARIA.
- Never remove focus outlines without a visible replacement that meets contrast (`:focus-visible`).
- Focus order follows visual and reading order. Avoid positive `tabindex`.
- Information is never conveyed by color alone (add text, icons, or patterns).
- Contrast: 4.5:1 for normal text, 3:1 for large text (24 px, or 18.66 px bold) and for UI component boundaries and focus indicators.
- Target size: at least 24×24 CSS px (WCAG 2.2 AA); aim for 44×44 on touch-first interfaces.
- Content reflows without horizontal scrolling at 320 CSS px width (except data tables, maps, and similar).
- Motion: honor `prefers-reduced-motion`; nothing flashes more than three times per second; auto-moving content can be paused.
- Time limits can be extended; sessions warn before expiry.
- Forms: visible labels, errors associated with fields (`aria-describedby`), error summary or focus on first invalid field on submit, `autocomplete` attributes for personal data.
- Page language set (`lang`), unique descriptive `<title>` per route.

## Quality gates

- Automated scan (for example axe) shows no violations on the changed screens, or each remaining one is explained.
- Every interactive element is reachable and operable by keyboard alone, with visible focus.
- Overlays trap focus while open and return it to the trigger on close.
- Dynamic status changes are announced.
- Layout works at 200% zoom and 320 px width.
- The report states which assistive technology and browser were used, or that none was.

## References

- [Widget patterns](references/patterns.md): keyboard and focus models for common custom widgets.
- [Quality checklist](references/quality-checklist.md): manual test script.
