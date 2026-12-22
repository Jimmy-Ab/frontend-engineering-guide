# Search, Filtering, and Pagination

## URL as the source of truth

Store query, filters, sort, and page (or cursor) in the URL query string:

```text
/invoices?q=acme&status=overdue&status=draft&sort=-dueDate&page=2
```

- Parse and validate parameters on read: unknown values fall back to defaults, numbers are clamped, and invalid sort fields are ignored. The URL is user input.
- Omit parameters that equal their defaults to keep URLs clean and canonical.
- Use `replace` (not `push`) for keystroke-level updates such as typing a query, so the back button is not flooded; use `push` for deliberate changes like applying filters or changing page, if the product wants those in history.
- Changing a query or filter resets pagination to the first page.
- Render the server response for the URL's parameters on first load (server-side where the framework supports it) so shared links and reloads work.

## Debouncing search input

- Update the input's displayed value immediately; debounce the URL update and request.
- Typical delay: 250–500 ms. Shorter for fast local filtering, longer for expensive server searches.
- Submit immediately on Enter, and when the input is cleared.
- Do not search below a meaningful minimum length if results would be useless (often 2 characters), but always allow clearing.
- Filtering a small, already-loaded list in memory needs no debounce or request.

## Cancelling stale requests

Responses can arrive out of order. Either:

- Abort the previous request when a new one starts (`AbortController`, or the data library's built-in cancellation via the query key), or
- Tag each request and ignore responses that do not match the latest parameters.

Data libraries that key queries by parameters (TanStack Query, SWR, framework loaders) handle this when the parameters are part of the key.

## While new results load

- Keep the previous results visible with a subtle loading indicator (dim or spinner in the toolbar) instead of replacing them with a skeleton. This avoids flashing and preserves scroll position.
- Show a skeleton only on first load.
- Announce result counts politely to screen readers after results settle ("24 results").

## Empty versus no results

- **Empty:** no data exists yet. Explain and offer the creation or import action.
- **No results:** data exists but the query or filters match nothing. Show the active query and filters, and offer "Clear filters" or suggestions.

## Pagination options

| Type | Use when | Notes |
|---|---|---|
| Numbered pages (offset) | Users need to jump to a page or know totals; data is fairly stable | Offset queries slow down on large tables; rows shift if data changes between pages |
| Cursor ("next/previous") | Large or frequently changing data, APIs that return cursors | No random access; store the cursor in the URL for reload |
| "Load more" button | Feeds and catalogs where browsing is linear | Keep loaded items on back navigation; make the button reachable by keyboard |
| Infinite scroll | Continuous feeds where position does not matter | Footer becomes unreachable, harder for keyboard and screen-reader users, position lost on return. Prefer "Load more" unless the product demands it, and offer a fallback button |

Always render pagination controls as links or buttons with clear accessible names ("Page 3", "Next page"), and indicate the current page with `aria-current="page"`.

## Sorting

- Sortable column headers are buttons inside `th` elements, with `aria-sort` on the `th`.
- Use a stable secondary sort (for example by ID) so equal values do not reorder between pages.
- Sort on the server when data is paginated on the server; sorting one page client-side is wrong.

## Facets and filters

- Show the active filters as removable chips with a "Clear all" action.
- Show counts per facet only if the backend provides accurate ones.
- On mobile, a filter panel in a dialog with an explicit "Show N results" button is clearer than live filtering behind an overlay.

## Verification

- Type quickly, then pause: only the final query's results appear.
- Reload and use back/forward: the same query, filters, sort, and page are restored.
- Apply a filter on page 3: pagination resets to page 1.
- Throttle the network: previous results stay visible while new ones load.
- Search for something that does not exist: the no-results state appears with a way to recover.
