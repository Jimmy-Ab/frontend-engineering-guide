# Motion Patterns

Twenty interaction patterns that can make an interface feel responsive and finished, with the conditions under which each one helps or hurts. The base rules (purpose, duration ranges, easing direction, `transform`/`opacity`, interruptibility, reduced motion) are in [design foundations](design-foundations.md#motion); this file applies them to specific patterns and does not repeat them.

Use a pattern only when it explains a change, confirms an action, or preserves spatial continuity. Most screens need two or three of these, not twenty.

## Shared conventions

### Timing and easing tokens

Define these once and use them everywhere, so the same kind of change always moves the same way. Extend the project's existing tokens if it has them.

```css
:root {
  --motion-fast: 120ms;    /* hover, press, small swaps */
  --motion-base: 200ms;    /* menus, toasts, reveals */
  --motion-slow: 320ms;    /* larger movement, drawn checkmarks */
  --ease-out: cubic-bezier(0.2, 0, 0, 1);         /* entering */
  --ease-in: cubic-bezier(0.4, 0, 1, 1);          /* exiting */
  --ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);    /* moving between states */
  --ease-overshoot: cubic-bezier(0.34, 1.56, 0.64, 1); /* small, celebratory pops only */
}
```

Exits are usually faster than entrances (about two thirds of the duration). Overshoot is for pops and confirmations, never for menus or layout.

### Reduced motion

Put movement (translation, scaling, rotation, shaking, particles) behind an opt-in query, and keep the state change and any short fade outside it, so reduced motion keeps what each pattern below says remains:

```css
.toast { transition: opacity var(--motion-base) var(--ease-out); }

@media (prefers-reduced-motion: no-preference) {
  .toast { transition-property: opacity, transform; }
  .toast[data-entering] { transform: translateY(8px); }
}
```

In JavaScript-driven motion, check `window.matchMedia('(prefers-reduced-motion: reduce)')` and listen for changes. Reduced motion never removes the feedback itself: the state change, message, or confirmation still happens. A global reset that shortens all animations under `prefers-reduced-motion: reduce` is a reasonable safety net for third-party components, but it also removes the fades, so do not rely on it alone.

### Input parity

- Hover effects apply only where hover exists: wrap them in `@media (hover: hover) and (pointer: fine)`.
- Anything revealed on hover is also revealed on `:focus-visible` (or `:focus-within`) and reachable by tap on touch devices.
- Use pointer events (`pointerenter`, `pointermove`, `pointerleave`) rather than separate mouse and touch handlers.
- Motion never replaces an accessible name, state attribute, or status message; it accompanies them.

### Performance

- Animate `transform` and `opacity`. `filter`, `clip-path`, `background-position`, and SVG filters cost more; keep them to small areas and short durations.
- Set `will-change` only during the interaction and remove it afterwards.
- Throttle pointer-driven updates with `requestAnimationFrame`.
- Verify with the browser's Performance panel at 4× CPU throttling; dropped frames on mid-range devices mean the pattern is too heavy.
- Use the project's existing animation library if it has one. Every pattern here can be built with CSS, the Web Animations API, and SVG, so do not add a dependency for them.

## Patterns

### 1. 3D tilt

- **Purpose:** gives a showcase element (product image, feature card, pricing hero) a sense of depth by rotating it slightly toward the pointer.
- **Avoid:** forms, tables, dense lists, text-heavy cards, and anything users read or click repeatedly. Never on more than one or two elements per view.
- **Behavior:** on `pointermove`, map pointer position to `rotateX`/`rotateY` within ±6° (rarely more than 10°) inside a parent with `perspective: 800px` or similar. On `pointerleave`, ease back to flat. An optional highlight can follow the pointer.
- **Timing:** follow the pointer directly (no transition while moving); return over `--motion-slow` with `--ease-out`.
- **Accessibility:** decorative only; focus gets the normal focus style, not tilt. Disabled on touch (no hover) and under reduced motion: the element stays flat.
- **Performance:** update a CSS custom property or `transform` once per animation frame; never read layout (`getBoundingClientRect`) on every move without caching it on `pointerenter`.

### 2. Number pop in

- **Purpose:** draws attention to a changed or newly loaded metric (counter, total, score) by counting up or scaling in briefly.
- **Avoid:** values that update continuously (live prices, timers), tables of numbers, and any value users need to read precisely while it changes.
- **Behavior:** the final value is set in the DOM immediately; the visual count or pop runs over it. Count-ups run once per meaningful change, not on every re-render.
- **Timing:** scale pop 0.9 → 1 over `--motion-base` with `--ease-overshoot`; count-ups at most about 600–800 ms, ending with `--ease-out`.
- **Accessibility:** use `font-variant-numeric: tabular-nums` so digits do not shift width. Screen readers should receive only the final value; if the change must be announced, put the final value in a polite live region once. Under reduced motion, show the final value with at most a short fade.
- **Performance:** cheap; drive count-ups with `requestAnimationFrame` and stop when finished. Do not animate dozens of counters at once.

### 3. Text state swap

- **Purpose:** shows progress of an action in place, for example a button that reads "Save", then "Saving…", then "Saved".
- **Avoid:** swaps that only decorate (rotating marketing words) or text that changes faster than people can read it.
- **Behavior:** the old label slides or fades out and the new one in, vertically by a few pixels. The control keeps its width (stack labels in one grid cell or set a `min-width`) so nothing around it shifts. The final state ("Saved") appears only after the action really succeeded, and reverts to the default label after about 2 seconds.
- **Timing:** `--motion-fast` out with `--ease-in`, `--motion-base` in with `--ease-out`.
- **Accessibility:** focus stays on the control. Announce the outcome through a polite live region (or the button's own accessible name if it changes), and mark pending work with `aria-busy` or `aria-disabled` as the project's pattern does. Under reduced motion, swap text instantly.
- **Performance:** negligible; avoid measuring text widths on every swap.

### 4. Confetti burst

- **Purpose:** celebrates a rare, meaningful milestone: finishing onboarding, a first sale, a completed purchase.
- **Avoid:** routine actions (saving, sending a message), errors or partial success, professional or serious contexts, and repeated triggers in one session.
- **Behavior:** a short burst from the triggering element or top of the viewport, falling and fading out on its own. It never blocks input (`pointer-events: none`) and never covers the confirmation message.
- **Timing:** about 1–1.5 s total, particles decelerating with `--ease-out`; no looping.
- **Accessibility:** purely decorative (`aria-hidden="true"`); the milestone is communicated in text. Avoid strobing colors; nothing may flash more than three times per second. Under reduced motion, skip the burst entirely.
- **Performance:** draw on a single `<canvas>` or a capped set of transformed elements (around 50–150 particles), remove it when finished, and skip it on low-power devices if the project detects them.

### 5. Gooey plus reveal

- **Purpose:** a plus button that expands into a small set of related actions (speed dial), with a liquid joining effect that shows the actions came from the button.
- **Avoid:** primary navigation, more than about five actions, and dense UI where the effect distracts. If the effect cannot run smoothly, use a plain scale-and-fade reveal instead.
- **Behavior:** the plus rotates 45° into a close icon; action buttons emerge along a line or arc with a short stagger. The gooey look comes from an SVG filter (`feGaussianBlur` plus `feColorMatrix`) applied to the group during the transition only.
- **Timing:** open over `--motion-base` with 30–40 ms stagger, `--ease-out`; close faster with `--ease-in`, reverse order.
- **Accessibility:** the trigger is a `<button>` with `aria-expanded` and an accessible name that reflects the state ("Open actions" / "Close actions"); each action has a visible or accessible label. Escape closes and returns focus to the trigger; Tab order follows the visual order. Under reduced motion, show the actions with a fade and no blur filter.
- **Performance:** SVG blur filters repaint every frame; keep the filtered area small, remove the filter when the animation ends, and test on mobile.

### 6. Icon swap

- **Purpose:** shows a two-state change on an icon button: play/pause, copy/copied, show/hide password, menu/close.
- **Avoid:** changing icons that do not represent a state change, or swapping between icons users may not recognise without a label.
- **Behavior:** the outgoing icon scales down (to about 0.8) and fades while the incoming icon scales up from about 0.8 and fades in, optionally with a small rotation. Both occupy the same box, so the button never resizes.
- **Timing:** `--motion-fast`, `--ease-out` in and `--ease-in` out.
- **Accessibility:** the accessible state must change too: update `aria-pressed` for toggles, or the accessible name ("Show password" / "Hide password"). Temporary confirmations such as "Copied" are announced politely. Under reduced motion, swap instantly.
- **Performance:** negligible; keep both icons in the DOM rather than re-mounting SVGs.

### 7. Success check

- **Purpose:** confirms that an action completed: payment accepted, form submitted, file uploaded.
- **Avoid:** showing it before the server confirms the result, or for actions whose success is obvious from the next screen.
- **Behavior:** a circle fills or scales in, then the check mark draws with an SVG `stroke-dashoffset` animation. A short text confirmation appears beside or below it and stays.
- **Timing:** circle `--motion-base` with `--ease-out`; check draw `--motion-slow`; total under about 600 ms.
- **Accessibility:** the confirmation text carries the meaning and is announced through a polite live region or by moving focus to the confirmation heading on a new view. Under reduced motion, show the completed check without drawing.
- **Performance:** cheap SVG stroke animation; avoid animating large blurred glows behind it.

### 8. Avatar group hover

- **Purpose:** lets overlapping avatars (collaborators, assignees) spread slightly so individual people can be identified.
- **Avoid:** when names matter enough that they should simply be visible, or in very small groups where nothing overlaps.
- **Behavior:** on hover or focus, the hovered avatar lifts (`translateY(-2px)`, slight scale) and neighbours shift apart with `transform` only, so the row's layout box does not change. A tooltip or popover shows the person's name; the "+N" chip opens the full list.
- **Timing:** `--motion-fast` with `--ease-out`; return with `--ease-in`.
- **Accessibility:** each avatar has an accessible name (`alt` text or label); the group has a label such as "Assigned to 5 people"; "+N" is a button that opens the list. Names must be reachable by keyboard focus and by tap on touch devices, not hover alone. Under reduced motion, keep the tooltip and remove the movement.
- **Performance:** transforms only; avoid re-laying out the row on hover.

### 9. Card stack hover

- **Purpose:** hints that more items sit behind a top card (recent files, a collection, a notification group) by fanning the stack slightly.
- **Avoid:** primary content that users need to read in full, and stacks where the hidden cards cannot be reached any other way.
- **Behavior:** on hover or `:focus-within`, back cards translate and rotate a few pixels or degrees to peek out; activating the stack expands it or opens a full view.
- **Timing:** `--motion-base` with `--ease-out`, back cards staggered by 20–30 ms.
- **Accessibility:** the stack is a single focusable control with a label that states the count ("3 recent files"); expanding is possible by keyboard (Enter or Space) and tap. The fan is decorative. Under reduced motion, show a static offset stack.
- **Performance:** transforms only; render at most three or four visual layers.

### 10. Error state shake

- **Purpose:** signals that an attempt was rejected, such as a wrong password or a failed submit, at the moment it happens.
- **Avoid:** validation while typing, repeated shaking on every failed keystroke, and using the shake without a written error.
- **Behavior:** a short horizontal shake of the field or form (a few oscillations of 4–8 px) on submit failure, together with the error message, error styling, and `aria-invalid="true"` on the field.
- **Timing:** about 300–400 ms total, `--ease-in-out`; runs once per failed attempt.
- **Accessibility:** the error message is linked with `aria-describedby` and announced (or focus moves to the first invalid field, following the form's pattern). Under reduced motion, no shake; the border, icon, and message remain.
- **Performance:** a single `transform` keyframe animation.

### 11. Input clear with dissolve

- **Purpose:** confirms that a search or text field was cleared by fading the old text away instead of making it vanish.
- **Avoid:** fields where clearing loses significant work (long text) without undo, and delaying the actual clear until the animation ends.
- **Behavior:** a clear button appears when the field has a value. Activating it clears the value in state immediately, plays a brief fade and blur of a visual copy of the old text, and keeps focus in the input. Escape can clear search fields where that is the platform convention.
- **Timing:** `--motion-fast` to `--motion-base`, `--ease-in`.
- **Accessibility:** the clear button is a real `<button>` with a label such as "Clear search", reachable by keyboard and at least 24×24 px. Under reduced motion, clear instantly.
- **Performance:** `filter: blur()` on a small text overlay only, removed afterwards.

### 12. Skeleton load and reveal

- **Purpose:** keeps the layout stable and shows that content is coming when loading takes noticeable time.
- **Avoid:** loads that usually finish within about 300 ms (show nothing, or delay the skeleton), skeletons that do not match the final layout, and skeletons that stay forever when a request fails.
- **Behavior:** the skeleton uses the final content's dimensions so nothing shifts when data arrives. After a short delay (about 200–300 ms) it appears; once shown, keep it visible for a minimum of roughly 300 ms to avoid flicker. Content crossfades in; errors replace the skeleton with an error state and a retry.
- **Timing:** optional shimmer cycle about 1.2–1.6 s, linear; reveal crossfade `--motion-base` with `--ease-out`.
- **Accessibility:** skeleton blocks are `aria-hidden="true"`; the region uses `aria-busy="true"` while loading, and an accessible loading message exists if the wait is long. Under reduced motion, show static placeholders without shimmer.
- **Performance:** animate a transformed gradient overlay (`translateX` of a pseudo-element) rather than `background-position` on many elements; measure layout shift (CLS) on reveal.

### 13. Text reveal

- **Purpose:** introduces a headline or key statement on a landing or onboarding screen by revealing lines or words in sequence.
- **Avoid:** body copy, app UI that people revisit, error messages, and any text people need to read immediately. Do not replay on every visit or scroll.
- **Behavior:** lines or words fade and rise a few pixels with a stagger, once, when the text first enters the viewport.
- **Timing:** each piece `--motion-slow` with `--ease-out`; stagger 30–60 ms per word or 80–120 ms per line; total under about 1 s.
- **Accessibility:** the full text exists in the DOM from the start. If text is split into spans for animation, expose the original string once (for example `aria-label` on the container with the spans `aria-hidden="true"`) so screen readers do not read word fragments or letters. Prefer splitting by words or lines, not characters. Under reduced motion, show the text immediately.
- **Performance:** limit to one heading per view; use `IntersectionObserver`, not scroll handlers.

### 14. Shimmer text

- **Purpose:** marks text as a live, in-progress status such as "Generating summary…" or "Syncing".
- **Avoid:** static labels, headings, links, and anything that remains on screen once the work is done.
- **Behavior:** a soft highlight sweeps across the text (gradient with `background-clip: text`, or a masked overlay). It stops and becomes normal text, or is replaced by the result, when the process finishes or fails.
- **Timing:** sweep about 1.5–2 s per cycle, linear, looping only while the process runs.
- **Accessibility:** the text must meet contrast at every point of the sweep, not only at its brightest. The status is announced once through a polite live region, not on each loop. Under reduced motion, show static text, optionally with an ellipsis or spinner that does not move.
- **Performance:** keep the effect to a single short line; prefer animating a transformed mask over `background-position` when many instances are visible.

### 15. Organic shimmer

- **Purpose:** a softer, less mechanical loading or "thinking" indicator: irregular, slowly drifting light across a placeholder or AI response area.
- **Avoid:** the same places as shimmer text, and any context where an irregular pattern reads as a rendering glitch. Do not use both shimmer styles in one product.
- **Behavior:** two or three blurred gradient layers drift at different speeds and directions so the motion does not repeat visibly. It ends with the content reveal.
- **Timing:** layer cycles of about 3–6 s with different lengths, `--ease-in-out`.
- **Accessibility:** decorative (`aria-hidden="true"`); loading state communicated as in pattern 12. Under reduced motion, show a static tinted placeholder.
- **Performance:** large blurred layers are expensive; use pre-blurred gradients (radial gradients) rather than live `filter: blur()`, limit the area, and pause when off-screen.

### 16. Dropdown menu morph

- **Purpose:** makes a menu or popover feel connected to its trigger by growing it out of the trigger.
- **Avoid:** select menus with many options where speed matters more than continuity, and morphs that delay the first interactive frame.
- **Behavior:** the panel scales or reveals from the trigger (`transform-origin` at the trigger edge, or `clip-path: inset()`), and its content fades in slightly after. Closing reverses quickly. Content is never scaled long enough to look distorted.
- **Timing:** open `--motion-base` with `--ease-out`; close `--motion-fast` with `--ease-in`.
- **Accessibility:** follow the menu button or listbox pattern: `aria-expanded` and `aria-controls` on the trigger, arrow-key navigation, Escape closes, focus returns to the trigger, and the menu is usable before the animation ends. Under reduced motion, use an opacity fade only.
- **Performance:** animate `transform` or `clip-path` on the container only; measure the trigger once at open.

### 17. Toast open and close

- **Purpose:** confirms a background result (saved, sent, undo available) without interrupting the current task.
- **Avoid:** errors that need user action (show them inline), critical information, and stacks of more than about three toasts.
- **Behavior:** the toast slides in from the edge nearest its position and fades; it auto-dismisses after enough time to read it (at least about 5 s, longer for longer text or when it has an action) and pauses while hovered or focused. Toasts can be dismissed with a close button and, on touch, by swiping.
- **Timing:** enter `--motion-base` with `--ease-out`; exit `--motion-fast` with `--ease-in`; remaining toasts move up with `--ease-in-out`.
- **Accessibility:** use a polite live region (`role="status"`) that exists before the message is inserted; reserve `role="alert"` for urgent messages. Toasts do not steal focus. Actions in a toast (Undo) must remain available for long enough, or also be offered elsewhere. Under reduced motion, fade without sliding.
- **Performance:** transforms and opacity only; avoid layout animations when the stack changes.

### 18. Like button

- **Purpose:** gives immediate, satisfying confirmation for a lightweight, reversible action: like, favourite, bookmark.
- **Avoid:** irreversible or costly actions, and exaggerated effects in professional tools.
- **Behavior:** the icon pops (scale 1 → about 1.2 → 1), fills with the active color, and may emit a small particle ring. The state updates optimistically and rolls back with an error message if the request fails. Rapid repeated taps settle on the final state rather than queuing animations.
- **Timing:** pop `--motion-base` with `--ease-overshoot`; un-like `--motion-fast` without particles.
- **Accessibility:** a `<button>` with `aria-pressed`; any count is updated in text. Under reduced motion, change color and fill only.
- **Performance:** a few transformed elements; no canvas needed.

### 19. Learn more hover

- **Purpose:** signals that a text link leads somewhere, typically with a small arrow nudge or an underline that grows.
- **Avoid:** links inside running body text (keep the normal underline there) and nudges large enough to make the text jump.
- **Behavior:** on hover and `:focus-visible`, the arrow moves 2–4 px in the direction of travel, or an underline grows from one side. The link remains identifiable as a link without hover (underline or clear styling).
- **Timing:** `--motion-fast` with `--ease-out`; return with `--ease-in`.
- **Accessibility:** link text describes the destination ("Learn more about pricing", or a visually hidden suffix); the arrow is decorative (`aria-hidden="true"`). Under reduced motion, keep the color or underline change and remove the movement.
- **Performance:** transform on the arrow, `transform: scaleX()` on an underline pseudo-element.

### 20. Checkbox check

- **Purpose:** makes the checked state clear and pleasant: the check mark draws in instead of appearing.
- **Avoid:** long checklists where many boxes are toggled quickly; keep the animation very short there or remove it.
- **Behavior:** the state changes immediately on click, tap, or Space; the box fills and the check mark draws over it. Unchecking reverses quickly. Indeterminate state shows a dash, with no draw.
- **Timing:** fill `--motion-fast`; check draw `--motion-base` with `--ease-out`.
- **Accessibility:** use a native `<input type="checkbox">` (styled with `appearance: none` or visually hidden behind a custom box) so keyboard, label clicks, form submission, and screen readers work; the label is part of the click target; focus is visible. Under reduced motion, show the checked state instantly.
- **Performance:** SVG stroke or a transformed pseudo-element; negligible.

## Review checklist for motion

Use when designing motion; `visual-quality-review` checks the result in the running app.

- [ ] Every animation has a purpose from the list above and appears where that purpose applies, not everywhere.
- [ ] Durations and easing come from the shared tokens; the same kind of change uses the same timing across the product.
- [ ] The underlying state, message, or value changes immediately; motion never delays or replaces feedback.
- [ ] Hover-triggered effects have keyboard (`:focus-visible`) and touch equivalents, or are purely decorative.
- [ ] Reduced motion keeps all feedback and removes or replaces movement as each pattern specifies.
- [ ] Nothing flashes more than three times per second; looping motion stops when the process ends.
- [ ] Animations use `transform` and `opacity` where possible, cause no layout shift, and stay smooth at 4× CPU throttling.
- [ ] No new animation dependency was added when the project's existing tools or CSS suffice.
