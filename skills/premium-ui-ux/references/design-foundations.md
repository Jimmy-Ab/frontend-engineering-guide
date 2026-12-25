# Design Foundations

Defaults for projects that lack their own system. When the project has tokens, use them.

## Typography

- **Typefaces:** one family is usually enough; two at most (for example, a display face for headings and a text face for body). Choose for legibility at the sizes you use most.
- **Scale:** use a modular scale with a small ratio for dense app UI (about 1.125–1.2) and a larger one for editorial or marketing pages (about 1.25–1.333). Example app scale in px: 12, 14, 16, 18, 20, 24, 30, 36.
- **Body text:** 16 px minimum for reading content on the web; 14 px is acceptable for dense app UI secondary text. Never rely on 12 px for essential content.
- **Line length:** about 45–75 characters for paragraphs (`max-width: 65ch` is a good start).
- **Line height:** about 1.5 for body text, 1.1–1.3 for large headings.
- **Hierarchy tools, in order of preference:** size, weight, color (neutral shades), spacing. Avoid underlines for emphasis and avoid all caps for long text.
- **Numbers:** use tabular figures (`font-variant-numeric: tabular-nums`) in tables, prices, and timers so columns align.
- **Tracking:** slightly negative letter spacing for large headings, default for body; positive tracking only for short uppercase labels, sparingly.
- **Fluid type** (`clamp()`) for marketing headings; fixed steps for app UI.

## Spacing and layout

- **Base unit:** 4 px, with an 8-based rhythm for most gaps. Example scale: 4, 8, 12, 16, 24, 32, 48, 64, 96.
- **Proximity:** spacing inside a group is smaller than spacing between groups. Use space to group before adding borders or backgrounds.
- **Grid:** align to a column grid on wide layouts; keep consistent page gutters (for example 16 px on mobile, 24–32 px on tablet and up).
- **Content width:** constrain reading content; let data tables and canvases use available width.
- **Alignment:** a strong left edge reads faster than centered blocks for anything beyond a short heading.
- **Density:** offer comfortable density by default for occasional-use screens; compact density for expert tools with heavy daily use.

## Color

- **Roles, not hues:** background, surface, surface-raised, text, text-muted, border, accent (primary action and selection), and semantic status (success, warning, danger, info).
- **Neutrals do most of the work.** One accent color; use it sparingly so it signals importance.
- **Contrast:** body text at least 4.5:1, large text and UI boundaries at least 3:1. Muted text must still meet 4.5:1 if it carries information.
- **Status** always pairs color with text or an icon.
- **Dark mode** is a separate palette, not an inversion: lower-contrast surfaces stacked by lightness, desaturated accents, and no pure black backgrounds behind long text. Test both themes.
- Define colors as tokens (CSS custom properties) so themes switch in one place.

## Surfaces, borders, and elevation

- Use the fewest layers that communicate structure: page background, a surface, and occasionally a raised surface (menus, dialogs, popovers).
- Prefer subtle borders or background contrast for grouping in app UI; reserve shadows for things that float above content.
- Shadows: soft, low-opacity, offset downward; larger blur for higher elevation. Two or three elevation levels are enough.
- Radii: pick a small set (for example 4, 8, 12 px) and apply them by component type. Nested radii should be smaller inside than outside (inner = outer − padding).

## Iconography and imagery

- One icon set, one stroke width, consistent sizes (for example 16 and 20 px) aligned to text.
- Icons support labels; they rarely replace them. Icon-only buttons need an accessible name and usually a tooltip.
- Imagery and illustration follow one style. Photos are real or clearly illustrative, never misleading.

## Motion

- **Purpose:** show cause and effect, maintain spatial continuity (where something came from or went), and confirm actions. If it does none of these, remove it.
- **Durations:** about 100–150 ms for small feedback (hover, press, toggle), 200–300 ms for component transitions (menus, dialogs), up to about 400 ms for large spatial movement. App UI should feel instant.
- **Easing:** ease-out (fast start, gentle stop) for entering elements; ease-in for exiting; avoid linear for UI movement. Spring physics suits draggable and gesture-driven UI. Linear suits only continuous loops such as spinners, progress, and shimmer.
- **Origin:** elements that open from a control (menus, popovers, tooltips, select lists) grow from that control: set `transform-origin` to the edge nearest the trigger and position the panel against it, so it is clear what opened them.
- **Stagger:** when several items appear together (a list, a grid, a menu's options), offset them by about 20–50 ms each instead of showing everything at once. Cap the total (animate roughly the first 6–10 items; the rest appear with the last one) so the whole group lands within about 400 ms. Stagger only on first appearance, not on every filter, sort, or re-render, and never delay interaction with items that are already visible. Under reduced motion, show the group together.
- **Properties:** animate `transform` and `opacity`; avoid animating layout properties.
- **Interruptible:** a new interaction should not wait for an animation to finish.
- **Reduced motion:** under `prefers-reduced-motion: reduce`, replace movement with fades or instant changes; never remove essential feedback.
- **Patterns:** timing tokens and per-pattern specs for 20 common transitions are in [motion patterns](motion-patterns.md).

## Micro-interactions

| Interaction | Feedback |
|---|---|
| Hover (pointer devices) | Subtle background or color change within about 100 ms; never the only affordance |
| Press | Immediate response on pointer down or key press: scale to about 0.96–0.98 (about 0.99 for large surfaces such as cards) and/or darken slightly, then spring back on release over about 150–200 ms with ease-out or a slight overshoot. Same feedback for Space/Enter as for click or tap; under reduced motion, darken only |
| Focus | Clear focus ring from `:focus-visible`, consistent across components |
| Toggle / checkbox | Instant state change; optimistic if safe |
| Async action | Button shows pending state inline; success confirmed in place or with a status message |
| Copy to clipboard | Inline "Copied" confirmation, announced politely |
| Destructive action | Confirmation for irreversible actions, or immediate action with undo |
| Drag | Lifted appearance, clear drop targets, keyboard alternative |
| Validation | Error appears on blur or submit, clears as soon as fixed |

## Responsive design

- Design mobile and desktop deliberately; do not just stack the desktop layout.
- Use content-driven breakpoints and container queries for components that appear in different widths.
- Keep primary actions reachable on small screens (sticky footer actions for long forms when appropriate).
- Replace hover-only interactions with visible controls on touch devices.
- Tables on small screens: prioritize columns, allow horizontal scroll inside the table, or switch to a list layout, chosen by the task.
- Test at about 360, 768, 1024, and 1440 px widths, and at 200% zoom.
