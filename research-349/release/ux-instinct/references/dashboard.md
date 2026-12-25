# Working through a queue

Trace one daily workflow across the table, filters, router, action handlers and dialogs. Match the product's intended selection scope. A page-local queue and an explicit cross-page selection require different behavior.

- Select A, filter to B, clear search, move a page, change sort and return. Check actual record identities and the action count. For cross-page batches, show how many items are hidden and make clearing all explicit.
- Search A then B, go Back, then Forward and reload. Compare URL, search field, facets, rows and page each time. Ignore stale responses. Reset facets and search atomically.
- Start an update, then select B. Let the first request finish. Repeat with A selected again. Match completion to the operation and selection revision. Check failure and retry when supported.
- Enter the destructive confirmation phrase, cancel, then reopen. Verify fresh intent in the dialog that owns the state. Prefer a component change to global DOM observers. Stay within the permitted edit scope and call out limitations.
- Verify keyboard dismissal in the topmost layer, including active text composition. Restore useful focus. Keep a path out of an empty result.
- Test the actual content width with the sidebar visible. Check the readable title, priority, selection scope, action hit targets and whether fixed controls cover rows or paging. Use a compact row layout when necessary.
- Test a realistically sized queue with repeated searches. Compare behavior and latency under the same conditions. Avoid rebuilding filters or normalizing strings once per column on every keystroke.

Use existing route types and supported runtime APIs. Run the app's strict type check as well as the production build.

After selecting a row, evaluate the function in ../scripts/occlusion.js with Playwright page.evaluate. It returns page-relative control indices and viewport centers covered by a toolbar or overlay. Inspect the screen and test the actual click before declaring a defect. The check ignores offscreen controls and does not assess contrast, text clipping or focus order.
