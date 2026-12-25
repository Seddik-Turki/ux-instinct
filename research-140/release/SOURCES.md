# UX Instinct · 91 topics

[Research update for 2.8](ux-instinct/references/reentry.md) links seven study abstracts and ten product guides to messaging, review, recovery and 3D inspection.

[Research update for 2.7](ux-instinct/references/analytics.md) links 13 study abstracts and four product guides to analytical tasks.

[Research update for 2.6](ux-instinct/references/evidence.md) covers 14 study abstracts and eight product guides, with paired checks and limits on interpretation.

The first 50 entries pair a public issue or proposal with a related standard, pattern or API. These are examples of friction and design context. A report can be resolved, disputed or specific to one platform. Some conventions are optional. The guidance is our synthesis, not a claim that a standard requires every detail.

## navigation

Returning to a dashboard can discard a carefully chosen filter set.

Restore shareable non-sensitive filters and page from the URL. Push detail once, restore focus and scroll on Back. Clear hidden selections after filtering. Preserve unrelated query keys.

[apache/superset #43057](https://github.com/apache/superset/issues/43057) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html)

Browser exercise — Build a filterable record list. Filter rows by substring on input.

## edits

An unsent draft can follow the wrong conversation when modes change.

Keep unsaved non-secret edits per record across switches. Isolate pending writes by record and revision. Coalesce repeats, retain failed input and reconcile uncertain saves before retry.

[openai/codex #55438](https://github.com/openai/codex/issues/55438) · [Related guidance](https://www.w3.org/WAI/tutorials/forms/multi-page/)

Browser exercise — Build an editing form for records A and B. Load their saved notes on switch. Start on A. Save updates the active record.

## media

A player can stop responding to familiar shortcuts in a transient state.

On a focused media surface F toggles fullscreen. Ignore editable targets, modifiers, repeat, IME and handled events. Sync controls on fullscreenchange. Preserve editor F for framing.

[FreeTubeApp/FreeTube #9101](https://github.com/FreeTubeApp/FreeTube/issues/9101) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html)

Browser exercise — Finish this media viewer. The button toggles fullscreen on #v. Keep the caption editable.

## chat

Confirming an IME candidate can unintentionally send a chat message.

Enter sends nonblank chat. Shift+Enter inserts a newline. Never send composing Enter including keyCode 229. Preserve unsent messages per conversation and isolate late failure from newer drafts.

[paperless-ngx/paperless-ngx #12998](https://github.com/paperless-ngx/paperless-ngx/issues/12998) · [Related guidance](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/isComposing)

Browser exercise — Implement a chat composer. Send appends the text as a list item then clears the field.

## dialog

Dismissing a dialog can leave subsequent keyboard commands unusable.

Focus inside a modal, contain Tab, close only the top layer on Escape and restore trigger focus. Protect unsaved edits before dismissing.

[radix-ui/primitives #1546](https://github.com/radix-ui/primitives/issues/1546) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)

Browser exercise — Wire the modal dialog open and close buttons.

## tabs

Disabled tabs can break the navigation path to later tabs.

Use one tab stop. Horizontal arrows wrap past disabled tabs. Home and End jump. Keep focus, selection and panel aligned for automatic activation. Manual activation uses Enter or Space.

[mui/material-ui #21233](https://github.com/mui/material-ui/issues/21233) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/)

Browser exercise — Implement horizontal tabs with automatic activation. Show the panel for the selected tab.

## suggestions

Older search responses can overwrite newer matches.

Keep input focus. Arrows navigate results, Enter commits the active option outside composition. Escape dismisses without clearing the query. Ignore late responses after edits or dismissal.

[facebook/astryx #3587](https://github.com/facebook/astryx/issues/3587) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)

Browser exercise — Build autocomplete. Filter Paris and Prague by prefix and show li results. Selecting a suggestion fills the field and closes the list.

## upload

Choosing the same file twice may fail to fire another change event.

Offer file picking and dropping. Snapshot chosen files then reset the picker for same-file reselection. Validate both paths. Cancel and retry individually. Ignore late progress.

[whatwg/html #10724](https://github.com/whatwg/html/issues/10724) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)

Browser exercise — Implement file upload. On each change append one li with the selected file name. No network.

## sortable

Drag-only reordering excludes people unable to use the gesture.

Offer non-drag controls. Keep keyboard focus on the moved item or an available control within it, including at boundaries. Announce position. Restore order on cancellation.

[primefaces/primeng #19605](https://github.com/primefaces/primeng/issues/19605) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)

Browser exercise — Build a sortable list. The buttons move B up or down one place. Keep the elements.

## gallery

Automatic slides can move away while someone is using the keyboard.

Use previous/next buttons and focused left/right arrows, preserving text editing. Stop autoplay on focus or hover and offer pause. Restore originating thumbnail focus.

[vuetifyjs/0 #612](https://github.com/vuetifyjs/0/issues/612) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/)

Browser exercise — Create a carousel with three slides. Display the current slide number 1–3 in #o and wrap. Start on 1.

## calendar

Calendar navigation can lose keyboard users outside the picker.

Separate day focus from commitment. Use arrow navigation across date boundaries. Escape restores the opener without changing the date. Respect local calendar days.

[snehilvj/dash-mantine-components #734](https://github.com/snehilvj/dash-mantine-components/issues/734) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)

Browser exercise — Create a date picker. Open shows a grid of the three supplied days starting at day 1. Clicking a day sets #q to the day number and closes.

## checkout

Removing an item can leave the displayed cart out of sync.

Retain non-sensitive cart quantities across reload and Back. Enforce bounds and recalculate totals. Recheck availability and previous submissions before retrying. Never persist payment secrets.

[Shopify/buy-button-js #504](https://github.com/Shopify/buy-button-js/issues/504) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html)

Browser exercise — Wire shopping cart quantity buttons. Start with one unit at $5. Display numeric quantity in #q and numeric total in #o. Minimum one.

## menu

Tab can leave a person stuck in an action menu.

Open action menus by keyboard. Focus first enabled command. Arrows move between commands. Escape returns focus to opener. Let Tab exit. Preserve native editing menus.

[pkp/e2e #1171](https://github.com/pkp/e2e/issues/1171) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/)

Browser exercise — Build an action menu. Toggle with Actions and close when a command is selected.

## zoom

A map can take over a wheel gesture intended for the page.

Provide bounded keyboard and button alternatives for zoom. Require deliberate map engagement or a modifier for wheel zoom so ordinary page scrolling works. Cancel gestures cleanly.

[Leaflet/Leaflet #9448](https://github.com/Leaflet/Leaflet/issues/9448) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)

Browser exercise — Implement an interactive map with a zoom button. Display numeric zoom 1 to 3 in #o, starting at 1. Permit wheel zoom inside the map.

## toast

Fast updates can leave a notification timer in the wrong state.

Announce outcomes without taking focus. Pause auto-dismiss during hover and focus. Keep recovery available after dismissal. Avoid stacking duplicate announcements.

[fkhadra/react-toastify #782](https://github.com/fkhadra/react-toastify/issues/782) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)

Browser exercise — Wire the toast. Show the message on click and automatically hide it after 600 ms.

## auth

Autofilled credentials can appear populated yet fail to register.

Support password managers with username and current-password autocomplete for login. Allow paste and autofill. Keep invalid input recoverable without persisting secrets.

[home-assistant/frontend #51620](https://github.com/home-assistant/frontend/issues/51620) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html)

Browser exercise — Build a login form. Clicking Continue displays welcome in #o when both fields contain text. Use only local demo values.

## accordion

Screen reader users need to know which section is open.

Use heading buttons. Track aria-expanded and aria-controls against actual panel visibility. Enter and Space toggle. Preserve independent open panels unless exclusive behavior is required.

[react-bootstrap/react-bootstrap #5652](https://github.com/react-bootstrap/react-bootstrap/issues/5652) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/)

Browser exercise — Implement this accordion with independent sections. Toggle panels on header click.

## checkbox

A checked group can be announced as partly selected.

Reflect partial selection with native indeterminate or aria-checked=mixed. All selected checks the parent. None clears it. Recompute after individual changes. Preserve Space activation.

[carbon-design-system/carbon-addons-iot-react #3651](https://github.com/carbon-design-system/carbon-addons-iot-react/issues/3651) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/)

Browser exercise — Wire the select all checkbox to select and deselect both items.

## radio

Space may fail to select the focused radio option.

Outside toolbars arrow keys move focus and select together, wrapping around disabled options. Use one tab stop, Space to choose and exactly one checked option after selection.

[mui/base-ui #5042](https://github.com/mui/base-ui/issues/5042) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/radio/)

Browser exercise — Implement a radio group. Click an enabled option to set its aria-checked exclusively.

## switch

A switch can be hard to operate with assistive input.

Use role switch with stable label and synchronized aria-checked. Space toggles once without scrolling. Avoid firing twice on native controls.

[primefaces/primeng #18766](https://github.com/primefaces/primeng/issues/18766) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/switch/)

Browser exercise — Implement a custom switch control toggled on click.

## slider

A volume slider can become unreachable from the keyboard.

Expose min, max and current value. Support arrows by step and Home/End to bounds. Clamp and avoid page scroll on handled keys. Offer a precise alternative.

[shaka-project/shaka-player #8798](https://github.com/shaka-project/shaka-player/issues/8798) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/slider/)

Browser exercise — Build a custom slider. The plus button increases aria-valuenow by one within the range. Keep #v focusable.

## spinbutton

A step near a fractional upper bound can exceed the permitted value.

Up and Down step by the declared increment. Clamp at both ends including fractional bounds. Synchronize aria-valuenow. Preserve normal text editing when editable.

[facebook/astryx #5506](https://github.com/facebook/astryx/issues/5506) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/)

Browser exercise — Build a custom spinbutton. The plus button increases aria-valuenow by one within the range. Keep #v focusable.

## tree

Tree navigation can diverge from the expected expand and collapse keys.

Right expands then enters first child. Left collapses or returns to parent. Up/Down visit visible nodes only. Keep one tab stop and synchronize expanded state.

[adobe/react-spectrum #9918](https://github.com/adobe/react-spectrum/issues/9918) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/)

Browser exercise — Implement this tree view. Click the parent label to show or hide its children.

## grid

Moving cells can leave keyboard focus at obsolete coordinates.

Move DOM focus by one cell with arrow keys. Stop at edges for data grids. Use a single tab entry. Separate selection and navigation. Preserve caret keys during editing.

[vercel-labs/ui #571](https://github.com/vercel-labs/ui/issues/571) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/grid/)

Browser exercise — Build a data grid. Clicking a cell focuses it and sets aria-selected exclusively.

## toolbar

A layout mode can disrupt arrow navigation inside a toolbar.

Use one tab stop in a toolbar. Move focus with arrows along its orientation, skipping unavailable buttons without invoking them. Preserve navigation keys in embedded inputs.

[WordPress/gutenberg #49479](https://github.com/WordPress/gutenberg/issues/49479) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/toolbar/)

Browser exercise — Implement a horizontal toolbar. Clicking enabled buttons prints their label in #o.

## tooltip

Keyboard users can be unable to dismiss help that covers content.

Show help on keyboard focus as well as hover. Reference it with aria-describedby. Escape dismisses while focus stays put. Keep hover content reachable. Use a popover for interactive content.

[apache/echarts #21423](https://github.com/apache/echarts/issues/21423) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/)

Browser exercise — Implement a tooltip for Info on hover.

## disclosure

Choosing pressed versus expanded affects what a toggle communicates.

Use a button with aria-expanded synchronized in both directions. Enter and Space toggle once. Hide collapsed contents from tab order. Keep focus on the trigger.

[w3c/aria-practices #897](https://github.com/w3c/aria-practices/issues/897) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/)

Browser exercise — Implement a disclosure button that toggles details.

## splitter

A draggable divider can be inaccessible from the keyboard.

Use a focusable separator with orientation and current size. Arrow keys perpendicular to the divider resize within bounds. Offer a non-drag alternative.

[microsoft/fluentui #5239](https://github.com/microsoft/fluentui/issues/5239) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/windowsplitter/)

Browser exercise — Build a custom vertical pane splitter. The plus button increases aria-valuenow by one within the range. Keep #v focusable.

## listbox

The role of typeahead for navigating options can be overlooked.

Use Arrow keys, Home/End and prefix typeahead. Keep the active option visible. Distinguish focus and selection. Use roving focus or aria-activedescendant consistently.

[w3c/aria-practices #591](https://github.com/w3c/aria-practices/issues/591) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/)

Browser exercise — Build a single selection listbox. Click marks one option aria-selected. Use DOM focus for navigation.

## table

A sorting arrow alone may not communicate the direction of ordering.

Use real header buttons. Put aria-sort ascending or descending on the single sorted header. Compare numbers numerically. Keep focus and preserve equal-row order.

[rancher/dashboard #8191](https://github.com/rancher/dashboard/issues/8191) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/table/)

Browser exercise — Build a sortable table. Click Age to sort numerically ascending first and reverse on subsequent clicks.

## pagination

Changing filters can strand the user on a nonexistent results page.

Reset or clamp page when the result set shrinks. Guard boundaries even under repeated activation. Indicate current page and retain shareable position when appropriate.

[woocommerce/woocommerce-blocks #1198](https://github.com/woocommerce/woocommerce-blocks/issues/1198) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html)

Browser exercise — Implement pagination with one row per page from Apple, Pear, Kiwi. Next advances. Filter by substring on input. Display the current fruit in #o.

## search

Clearing a search can drop focus outside the field.

Clearing search restores input focus and refreshes results. Escape clears a focused query only after any suggestions are dismissed. Cancel obsolete searches.

[open-webui/open-webui #35675](https://github.com/open-webui/open-webui/issues/35675) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html)

Browser exercise — Wire the clear search button to empty the query.

## validation

Validation can send focus to the wrong error.

On failed submission identify errors in text, mark fields aria-invalid, link explanations and focus the first invalid field or summary. Preserve values and clear stale errors after correction.

[mui/base-ui #5284](https://github.com/mui/base-ui/issues/5284) · [Related guidance](https://www.w3.org/WAI/tutorials/forms/notifications/)

Browser exercise — Implement inline form validation. On submit show an error in #o if any field is empty. Clear the error on valid submission.

## submit

A repeated click can submit the same form twice.

Guard pending submissions synchronously including keyboard and repeated clicks. Show progress. Confirm success only after resolution. Explain failure and enable a safe retry.

[contao/contao #1933](https://github.com/contao/contao/issues/1933) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html)

Browser exercise — Implement a form submission button. Each submission calls window.sendOrder() returning a promise. Display Done in #o on success.

## password

Revealing a password can move the cursor away from the edit.

Toggle visibility without changing value, selection or caret. Expose the toggle state and keep it operable by keyboard. Allow paste. Never log or store credentials.

[ElemeFE/element #18573](https://github.com/ElemeFE/element/issues/18573) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html)

Browser exercise — Implement a show password toggle.

## otp

Segmented fields can block paste of a complete verification code.

Allow full code paste across boxes, filter input and preserve leading zeros. Advance on valid digits. Backspace in an empty box returns to the previous digit. Support one-time-code autofill.

[wso2/product-is #24933](https://github.com/wso2/product-is/issues/24933) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html)

Browser exercise — Build a three-digit OTP input with one digit per box. Show the combined digits in #o as they are entered.

## clipboard

A failed copy operation can be visible only in the developer console.

Wait for the clipboard promise before confirming. On rejection show a visible failure and manual copy path. Announce feedback without stealing focus.

[BaseIntelligence/bounty-challenge #37582](https://github.com/BaseIntelligence/bounty-challenge/issues/37582) · [Related guidance](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText)

Browser exercise — Copy the input value using navigator.clipboard.writeText on click. Show Copied in #o when successful.

## undo

Accidental deletion can leave no quick route to recovery.

For reversible deletion offer visible Undo. Restore the original item, position and relevant focus exactly once. Handle pending server changes. Confirm high-cost irreversible actions.

[mockoon/mockoon #2362](https://github.com/mockoon/mockoon/issues/2362) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html)

Browser exercise — Build a delete action for a list. Remove B from view on Delete.

## editor

A save shortcut can open the browser dialog while editing text.

When saving is supported in the focused editor, route Ctrl/Cmd+S through Save and prevent browser saving there. Preserve plain typing, composition and native undo.

[excalidraw/excalidraw #9281](https://github.com/excalidraw/excalidraw/issues/9281) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html)

Browser exercise — Build a document editor. Save copies the textarea value into #o.

## shortcuts

Typing can accidentally trigger single-key actions.

Scope printable shortcuts to the focused component. Ignore editable descendants, composing, repeated or handled events and unrelated modifiers. Provide visible controls and a way to disable global bindings.

[zen-browser/desktop #13889](https://github.com/zen-browser/desktop/issues/13889) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html)

Browser exercise — Implement a keyboard shortcut. Pressing X in the focused workspace increments the count in #o. Start at zero.

## skip

A skip link can scroll without establishing a useful next focus position.

Put a visible-on-focus skip link before navigation. Move scroll and actual focus to the main target using tabindex=-1 if needed. Next Tab should continue within content.

[GoogleChrome/modern-web-guidance-src #874](https://github.com/GoogleChrome/modern-web-guidance-src/issues/874) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/bypass-blocks.html)

Browser exercise — Wire a skip link to bypass the navigation and reach main content.

## motion

Nonessential animation can ignore a reduced-motion preference.

Respect prefers-reduced-motion at runtime. Replace smooth scrolling and nonessential motion with immediate state changes. Preserve the destination and feedback.

[raystack/apsara #677](https://github.com/raystack/apsara/issues/677) · [Related guidance](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)

Browser exercise — Implement animated scrolling to the destination with respect for motion preferences.

## video

An unexpected change in focus can disable playback shortcuts.

Focused video Space toggles playback without scrolling. Preserve typing and native button behavior. Reflect actual play, pause, ended and rejected play states. Keep captions accessible.

[iv-org/invidious #6089](https://github.com/iv-org/invidious/issues/6089) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)

Browser exercise — Implement a video player. Play button toggles the supplied video using play() and pause(). Include the editable caption field.

## infinite

Repeated loading events can fetch a page more than once.

Allow one in-flight request per page. Append unique results once. Keep a reachable load button and focus. Release pending state and allow retry on failure. Stop at the end.

[ant-design/ant-design-mobile #6704](https://github.com/ant-design/ant-design-mobile/issues/6704) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/feed/)

Browser exercise — Implement load more. Call window.fetchPage() on click and append its promised array of strings as list items.

## feed

Streaming updates can force readers away from older messages.

Follow appended content only if already near the end before insertion. Keep the reading position when scrolled away. Offer a jump to latest and avoid focus theft.

[egoist/chatwise-releases #1449](https://github.com/egoist/chatwise-releases/issues/1449) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/feed/)

Browser exercise — Build a live feed. Append another 40px tall row when Add is clicked. Start scrolled to the bottom.

## tags

Removing a tag can be difficult without a pointer.

Enter commits nonblank tags outside composition. Backspace removes or selects the previous tag only when the field is empty. Preserve ordinary editing. Provide labeled removal controls.

[adobe/react-spectrum #7483](https://github.com/adobe/react-spectrum/issues/7483) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)

Browser exercise — Build a tags input. Enter appends a tag as an li and clears the field.

## rating

Rating navigation can stop at the end instead of cycling.

Treat stars as labeled radio options. Arrow keys select and move focus together with wrapping. Keep one tab stop. Separate hover preview from the committed score.

[mui/material-ui #34202](https://github.com/mui/material-ui/issues/34202) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/radio/)

Browser exercise — Build a star rating. Clicking a star sets the numeric score in #o.

## wizard

Going back in a form can require data entry a second time.

Preserve non-sensitive values across steps and Back. Move focus to the new heading or first field and announce progress. Validate the current step without losing later input.

[w3c/wcag #4481](https://github.com/w3c/wcag/issues/4481) · [Related guidance](https://www.w3.org/WAI/tutorials/forms/multi-page/)

Browser exercise — Build a two-step wizard with Next and Back. Switch between the supplied sections.

## popover

A trigger can open a popover but fail to dismiss it consistently.

For dismissible nonmodal popovers Escape closes and restores trigger focus. Outside clicks close without stealing focus from the clicked target. Do not trap Tab.

[mui/base-ui #4466](https://github.com/mui/base-ui/issues/4466) · [Related guidance](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/)

Browser exercise — Build a nonmodal popover toggled by Settings.

## timer

A running timer can lack a way to pause and continue.

Prevent concurrent timers on repeated starts. Preserve remaining time across pause and resume. Reset cancels stale ticks. Use elapsed time to avoid drift. Announce completion once.

[raycast/extensions #12472](https://github.com/raycast/extensions/issues/12472) · [Related guidance](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)

Browser exercise — Build a countdown timer starting at 5 seconds. Show whole remaining seconds in #o. Start runs it, Pause stops it, Reset returns to 5 and stops.


## bulk

In the upstream task screen a selected row could disappear during filtering and return checked when search was cleared. An earlier simulated update could also clear the next batch. Snapshot the affected record identities and preserve later changes. Confirm destructive intent afresh. Make scope visible and keep controls reachable on small screens.

[Observed task implementation](https://github.com/satnaing/shadcn-admin/tree/de00d9aecf83d50a2aba9770fdf25c4811b39281/src/features/tasks) · [Related error prevention guidance](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html)

## Six workflow additions

See [Visual workflow checks](ux-instinct/references/workflows.md) for the tutorial links, frame observations, design decisions and counterexamples. These six entries use tutorial examples as design hypotheses. They do not claim measured product outcomes.

[Field checks and source links](ux-instinct/references/field.md) include historical examples, reports and original test ideas. No video or image assets included.

[2.8.2 trial follow-up](ux-instinct/references/decisions.md) connects four more abstracts with local browser findings.

[2.10 command checks](ux-instinct/references/commands.md) link 13 archived product guides.


## Additional product precedents for 2.13.7

## What survives a switch

[Mattermost’s sending guide](https://github.com/mattermost/mattermost/blob/337442fe8ea6eba5d8e7b5849a5e759d7b880c81/docs/main/end-user-guide/collaborate/send-messages.mdx) describes returning to work in progress. [Client preferences](https://github.com/mattermost/mattermost/blob/337442fe8ea6eba5d8e7b5849a5e759d7b880c81/docs/main/end-user-guide/preferences/manage-advanced-options.mdx) allow drafts to stay local. Test three different transitions separately. A room switch must preserve the message and its reply context. A reload should respect the existing persistence policy. Reopening in a fresh tab must not erase a queued operation. Avoid adding cross-device sync when the design calls for local drafts.

## A saved record needs a way back

[Obsidian version history](https://github.com/obsidianmd/obsidian-help/blob/50c20c5bae8441eb229711dd85c52f9c15f4e4b1/en/Obsidian%20Sync/Version%20history.md) gives a path to inspect a version before restoring. A storage key plus a success notice is insufficient. After a conflict close the app. Open the recovered copy by a label that tells it apart from the active version. Check its contents, then return and verify that the original is still intact. Make the action contextual to a real conflict.

## Reviewing an edit differs from choosing a suggestion

[VS Code’s review guide](https://github.com/microsoft/vscode-docs/blob/0f8c8340ba4c3cfeee0946b69cc1eae0b6f192bc/docs/agents/run/review-code-edits.md) distinguishes individual decisions from changes to a file or set. In an editor, accept and reject applied to proposed revisions concern the text and the decision about it. Route to review history. Suggestions in an input or an autocomplete list require a separate keyboard model. When both coexist, scope each to its owning surface.

## A cancelled gesture can end without release

[PlayCanvas input events](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/user-manual/user-interface/input.md) describes browser cancellation. Its [playback example](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/user-manual/audio/controlling-playback.md) ends seeking for either pointer release or cancellation. For an orbit viewer, test that the camera responds during drag, then remains still after cancellation and unpressed mouse movement. A return to the old angle and holding the last angle can both be valid. A color change on hover alone is ambiguous. Confirm geometry movement before scoring a failure.
