# Widget Patterns

Prefer native elements and established accessible primitives. Use these models when you must implement or verify a custom widget. The authoritative source for each is the WAI-ARIA Authoring Practices Guide (APG).

## Dialog (modal)

- Prefer the native `<dialog>` element with `showModal()`, or a proven primitive.
- `role="dialog"` (or `alertdialog` for urgent confirmation), `aria-modal="true"`, labelled by its heading (`aria-labelledby`).
- On open: move focus to the first meaningful control, or to the dialog heading if content needs reading first.
- While open: Tab cycles within the dialog; background is inert.
- Escape closes, unless closing would lose data, in which case confirm first.
- On close: return focus to the element that opened it.

## Disclosure (show/hide)

- A `button` with `aria-expanded` and `aria-controls` pointing to the region. `<details>/<summary>` is a native alternative.

## Menu button (actions menu)

- Trigger: `button` with `aria-haspopup="menu"` and `aria-expanded`.
- Menu: `role="menu"`, items `role="menuitem"`.
- Enter, Space, or Down Arrow opens and focuses the first item; Up/Down move; Home/End jump; Escape closes and returns focus to the trigger; typing a character jumps to a matching item.
- Use a menu only for actions. Site navigation is a list of links, not `role="menu"`.

## Tabs

- `role="tablist"`, each tab `role="tab"` with `aria-selected` and `aria-controls`, panels `role="tabpanel"` with `aria-labelledby`.
- Only the active tab is in the tab order (`tabindex="0"`; others `-1`). Left/Right move between tabs; Home/End jump.
- Decide automatic activation (arrow selects) or manual (arrow focuses, Enter/Space selects); use manual if panels load slowly.

## Combobox (autocomplete, searchable select)

- Input with `role="combobox"`, `aria-expanded`, `aria-controls` the listbox, and `aria-activedescendant` pointing to the highlighted option.
- Listbox `role="listbox"`, options `role="option"` with `aria-selected`.
- Down Arrow opens and moves; Enter selects; Escape closes (second Escape clears, if supported).
- Announce the result count politely ("5 results"), debounced.
- This is the hardest common widget. Use a library implementation whenever possible.

## Toast / status messages

- Container with `role="status"` (polite) for confirmations; `role="alert"` (assertive) only for urgent errors.
- The live region must exist in the DOM before the message is inserted.
- Do not auto-dismiss messages that contain actions or errors; if auto-dismissing others, allow enough time (at least 5 seconds plus reading time) and pause on hover and focus.
- Never put the only path to an action in a toast.

## Route changes in single-page apps

- After client-side navigation, move focus to the new page's `h1` (with `tabindex="-1"`) or to a skip target, and update `document.title`. Many frameworks' routers offer an announcer; confirm it is enabled.

## Data tables

- Use `<table>` with `<th scope>` and a `<caption>` or `aria-label`. Sortable headers contain a `button` and set `aria-sort` on the `th`.
- Do not use ARIA grid unless cells are interactive and you implement the full grid keyboard model.

## Skip link

- The first focusable element: "Skip to main content", visible on focus, targeting `<main id="main">`.

## Loading and busy states

- Mark updating regions with `aria-busy="true"` while loading; announce completion for long operations.
- Skeletons are decorative: hide them from assistive technology and provide a text alternative such as "Loading invoices".
