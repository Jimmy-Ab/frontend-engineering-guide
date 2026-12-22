# Accessibility — Manual Test Script

Run on every changed screen. Record the browser and assistive technology used.

## 1. Automated scan

- [ ] Run axe (browser extension, `@axe-core/playwright`, or equivalent) on each changed screen and state (including open dialogs and error states).
- [ ] Fix or explain each violation. A clean scan does not mean the screen is accessible.

## 2. Keyboard only (unplug the mouse)

- [ ] Tab reaches every interactive element in a logical order; nothing unexpected receives focus.
- [ ] Focus is always visible and has at least 3:1 contrast against its surroundings.
- [ ] Enter and Space activate buttons; Enter activates links; arrow keys work inside composite widgets.
- [ ] Escape closes overlays and focus returns to the trigger.
- [ ] No keyboard trap outside modal dialogs.
- [ ] Skip link works, if the page has repeated navigation.

## 3. Screen reader (at least one)

Common pairings: VoiceOver + Safari (macOS/iOS), NVDA + Firefox or Chrome (Windows), TalkBack + Chrome (Android).

- [ ] Page title and `h1` are announced and meaningful; heading outline makes sense.
- [ ] Every control announces name, role, and state (expanded, selected, checked, disabled).
- [ ] Form fields announce their label, required state, and error messages.
- [ ] Status updates (saved, error, results count) are announced without moving focus.
- [ ] Images convey their meaning; decorative images are silent.

## 4. Visual and preference checks

- [ ] Text contrast at least 4.5:1 (3:1 for large text); UI boundaries and icons at least 3:1.
- [ ] Zoom to 200%: no content lost or overlapping. Width 320 px: no horizontal scroll for regular content.
- [ ] Text spacing override (line height 1.5, paragraph spacing 2×, letter spacing 0.12em, word spacing 0.16em) does not clip text.
- [ ] `prefers-reduced-motion: reduce` disables or reduces non-essential animation.
- [ ] Forced colors / Windows High Contrast: controls and focus remain visible.
- [ ] Status is never communicated by color alone.
- [ ] Touch targets at least 24×24 CSS px.

## 5. Record

- Browser and version, assistive technology and version, screens and states covered, issues found, and what was not tested.
