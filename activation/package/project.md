<!-- ux-instinct:begin -->
## Interactive web UI

When building or changing how people interact with a website, apply the relevant UX Instinct guidance below alongside existing design rules. Skip this section for static content, styling alone, documentation and back-end tasks. Honor explicit user requirements. These instructions are included here so they work even when the skill file is not opened separately.


Preserve the existing design system, user requirements, host skill decisions and component behavior. Work within the requested scope. On review requests, report findings without editing. On implementation requests, integrate missing behavior into the actual path users take.

Inspect the current route, active controls, platform and library defaults. Apply only the relevant field guide below. Skip irrelevant behaviors.

For each consequential gesture, identify its owner, intended visible outcome and a nearby situation in which the same action should do nothing or do something else. Prefer native behavior. Avoid adding global bindings or persistence by habit. If a convention conflicts with an existing action, preserve the existing action. If data could be lost or scope is ambiguous, keep the action reversible or request a product decision.

Verify pairs on synthetic data when tools permit. Try the expected action, then interrupt or change context and repeat. Observe the destination, active element, visible values and actual affected records. A success message alone proves little. Fix regressions within scope. Distinguish observed passes from inferred behavior and untested cases in the requested output format. Never mutate live user records to test a hypothesis.

## Records and forms

### Return to a task

Distinguish a navigation from a refinement. Store shareable query, facets and page together in the URL. Hydrate before first render, validate bounds, and rehydrate on history traversal. Replace transient refinements to avoid a history entry per letter. Push detail once. Back should return to the exact prior list and Forward should reopen the record. A direct detail link needs a usable way up without blindly leaving the app. Never include private values in URLs.

Preserve list scroll and the invoking control per history entry. After rendering data, restore the visible anchor and focus the original control without scrolling it away. If a detail view replaces the list, move focus into the new context. If an anchor disappears, choose a nearby valid item. Check a second page after refresh and an empty result after a filter change.

### Bulk actions

Track stable record IDs. For paged data, scope a header checkbox to the visible page unless the product explicitly offers all matches. Keep count and checked or mixed state consistent after each individual change. Make any off-page selection obvious before committing. Clear stale selection when the result set changes unless deliberate cross-query selection is an explicit feature. Verify the actual affected IDs after changing page and filter. Reconcile page bounds after removal.

### Edits

Separate last confirmed value, local draft and in-flight snapshot by record. A delayed response belongs to the originating record and revision. Preserve newer typing and avoid replacing a different record's view. For non-sensitive unfinished work, restore a per-record session draft after interruption within the same tab where appropriate. Clear it on matching success, discard or account change. Never restore a draft into another record. Avoid silent overwrites of newer remote data.

Coalesce repeated submissions until the operation settles. Retain input and make retry possible on confirmed failure. When the server may have committed despite a lost reply, check the authoritative value or reuse the same operation key on retry if supported. A distinct edit gets a distinct key. Do not claim success before confirmation. Test a slow double action, retry and navigation while saving.

## Input ownership

For an immersive media viewer with a fullscreen control, consider a discoverable F shortcut while the viewing surface itself has focus. Keep the button operable and synchronize its label with actual fullscreen changes, including browser exits. Preserve an editor's existing F for frame selection. Do not infer a shortcut from a decorative image or static page.

Attach to the narrowest focusable owner. A bubbling event from a descendant is not necessarily owned by that surface. Respect handled events, browser modifiers, repeat, composition and editable controls including contenteditable. Keep native text selection, Space, Enter and editing shortcuts intact. Scope character-only shortcuts to focus or provide a way to disable or remap them.

Try an intended action twice to test reversal. Hold the key, type the same letter in search and edit a caption. Confirm an existing binding fires once. For nested overlays, dismiss the topmost layer before the parent and restore focus logically. Prefer the host widget's focus management. For text submission check Enter during composition with an actual input method where available.
<!-- ux-instinct:end -->
