# Short commands and the state they depend on

## Viewer recovery

Use one selection state for mesh hits, the parts list and keyboard actions. Offer a focusable route to visible objects. For a small numbered set, matching digits can help. For larger scenes prefer a navigable list. If arrows move between objects, use their projected directions after orbit and preserve a keyboard route to move the camera. Keep shortcuts out of text fields and composition.

Make clearing discoverable next to the selected name, using an existing menu option or compact labeled action. Test it without a keyboard. Show all restores visibility. A missed click while isolated should leave the inspected part in view. Track visibility independently so clearing the highlight can keep that view. If a focused action disables itself, hand focus to its enabled counterpart or the part selector. Try Enter on Isolate, then Enter on Show all and check the focus ring after each step.

Use a blank tap or Escape to clear when selection owns dismissal. Let dialogs, active gestures and fullscreen exit take priority. Never clear on release after orbit, pan or pinch. Reconcile hidden geometry, labels and selection after isolation or showing all parts.

Where reset exists, share it with Home when free. Cancel residual movement and restore camera position, target and zoom together. Preserve selection. Test mid-motion and check again after several frames. Keep pan, orbit and zoom discoverable. Fit the visible bounds in both dimensions on narrow screens, allowing for overlays. Recheck after fullscreen, resizing and returning to the full assembly.

Open only the active section. These archived guides illustrate conventions in specific products. The tests are engineering inferences, and the product's permissions, data model and native controls take precedence.

## Schedule and find messages

[Mattermost scheduling](https://github.com/mattermost/mattermost/blob/337442fe8ea6eba5d8e7b5849a5e759d7b880c81/docs/main/end-user-guide/collaborate/schedule-messages.mdx) describes a scheduled list, rescheduling and failure when the channel no longer accepts a post. Attachment policy can differ across products. The visible schedule and the actual delivery time must agree. Keep the planned time and destination together. If only local execution is possible, represent that limitation honestly. A tab timer cannot promise delivery while the app is closed.

Schedule in one room. Type another message. Return to the scheduled item, change the time and cancel it before delivery. Check the original scheduled job and its revision, the other draft, and the correct room. In an isolated test let delivery finish during cancellation. Report the observed outcome. A pending cancellation is not proof the message was withdrawn.

[Mattermost search](https://github.com/mattermost/mattermost/blob/337442fe8ea6eba5d8e7b5849a5e759d7b880c81/docs/main/end-user-guide/collaborate/search-for-messages.mdx) supports team scope and jumping into context. Search for a phrase that appears in two rooms. Open the second result, then go back. Preserve the private query, scope, focus and scroll position in the appropriate session. If access changes before opening, do not reuse an unauthorized snippet. A search should not mark a whole thread read just because a preview loaded.

## Revisions and collaboration

[Co-editing](https://github.com/ONLYOFFICE/web-apps/blob/f79972a400c3a696490094961772d1f86fac1b82/apps/documenteditor/main/resources/help/en/HelpfulHints/CollaborativeEditing.htm) and the [collaboration tab](https://github.com/ONLYOFFICE/web-apps/blob/f79972a400c3a696490094961772d1f86fac1b82/apps/documenteditor/main/resources/help/en/ProgramInterface/ReviewTab.htm) in ONLYOFFICE connect review, comments and document versions. Show only existing actions. Do not turn a collaboration request into a new permanent dashboard. Apply a local decision while a different paragraph changes elsewhere. Undo without replacing that other contribution.

[File recovery](https://github.com/obsidianmd/obsidian-help/blob/50c20c5bae8441eb229711dd85c52f9c15f4e4b1/en/Plugins/File%20recovery.md) and [sync history](https://github.com/obsidianmd/obsidian-help/blob/50c20c5bae8441eb229711dd85c52f9c15f4e4b1/en/Obsidian%20Sync/Version%20history.md) in Obsidian have different purposes. When history exists, explain the scope of the snapshot and preserve the current draft through comparison and cancellation. Know which version was actually saved. Do not invent a retention window or promise a permanent backup. Reopen the recovered result from the normal entry list.

## Picking, selection and camera control

[PlayCanvas picking](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/tutorials/entity-picking.md) and [screen-space picking](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/user-manual/gaussian-splatting/building/picking.md) illustrate different implementations. Preserve the renderer. Test the user's result, including a small pick target after resizing, depth ordering, exclusions and parent-versus-child selection. With [tree synchronization](https://github.com/FreeCAD/FreeCAD-documentation/blob/0499378a238ce4c77c643b9cc4a03d0947381e45/wiki/Std_TreeSyncSelection.md), reveal the chosen object in the hierarchy only when linking is intended. A tree highlight should not silently change geometry.

[Box element selection](https://github.com/FreeCAD/FreeCAD-documentation/blob/0499378a238ce4c77c643b9cc4a03d0947381e45/wiki/Std_BoxElementSelection.md) changes a selected set. [Box zoom](https://github.com/FreeCAD/FreeCAD-documentation/blob/0499378a238ce4c77c643b9cc4a03d0947381e45/wiki/Std_ViewBoxZoom.md) changes a view. [Fit all](https://github.com/FreeCAD/FreeCAD-documentation/blob/0499378a238ce4c77c643b9cc4a03d0947381e45/wiki/Std_ViewFitAll.md) uses visible objects. Verify that an invisible outlier cannot shrink everything else to a dot. A tiny, empty, or cancelled rectangle must leave a recoverable view. [Camera controls](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/user-manual/graphics/cameras/camera-controls.md) can mean orbiting, flying or panning. Preserve existing mappings. A drag on the viewport must not silently become a selection on release.

### Check the selected object

Test a thin edge, an overlapping pair and a small child mesh at desktop and phone sizes. Follow the first hit to its owning part. If a neighboring surface blocks a frequent target, try a clearer initial angle or an alternate view. Adjust spacing only in a schematic or exploded layout where allowed. Preserve physical coordinates and depth order. Keep an alternate route to obscured objects.

Pick two visible siblings in succession from the tree. With the sidebar covered, can you tell which part is selected? With the viewport covered, can you identify its row? Try keyboard activation, touch and picking the mesh. Leave the camera in place. Reuse the renderer’s selection effect where available. Preserve original materials, transparency and depth. A hidden or fully occluded part should leave no floating contour unless the app intentionally displays through geometry. Show it again, orbit, and verify the cue follows only the selected part. Test with duplicate names and a collapsed ancestor.

### Writes from an older tab

Open two tabs. Schedule in the first and send to another room in the second. Reopen from storage and count both. Repeat with a job present before opening the second tab, then cancel in the first. A later draft save in the second must not resurrect it. Include navigation, clock ticks and startup writes. Prefer a transaction or conditional update against the authoritative revision. A fresh read alone cannot prevent simultaneous writes. Keep canceled and delivered jobs from being replayed by stale clients.

For notes, replace a paragraph in each tab. Try different documents, then the same document. Save while storage is unavailable, continue typing, then retry. An old acknowledgement must not clear newer pending work. Reopen from another tab. Check the actual contents of both records or the offered recovery copy. If a new copy was needed, make its identity clear where the user resumes editing.

### Overlapping edits

Two tabs reading the latest value can both read the same revision. Test an intervening write immediately before commit. A third view should reopen both independent changes. When a shared store supports transactions or conditional updates, apply the change inside that boundary and handle a rejected revision. When coordinating browser tabs with a named lock, use one name for all writers of the shared store and read inside the lock. That only coordinates cooperating clients. Capture the intended record and edit at input time. Once queued, the user may switch documents. Keep newer typing and preserve unsaved work if coordination fails. Never report a successful save just because it entered a queue.

For tree selection, inspect a smooth rounded form and a faceted one against light and dark backgrounds. An edge drawn around every triangle can change how the material reads. Check that an active cue distinguishes both shapes while leaving the resting view alone.

### After the last edit

Open different notes in two views. Commit one edit, allow pending work to finish, then count writes while idle. Expect none from these views. Never call save unconditionally from a storage or sync notification. Refresh clean records, preserve dirty input, and reconcile against its actual base. Keep active selection, scrolling and focus local to each view. A preference for where to resume can be stored separately. Confirm neither tab jumps when the other changes records. A lock alone can serialize a feedback loop indefinitely.

### Find the restored work again

Recover a copy twice within one displayed minute. Return from another notebook. Can someone choose the correct copy before opening it? Use the existing list label or metadata to distinguish the original, recovered copy and subsequent copies. Include a consistent accessible name. Keep the underlying title intact when the product treats it as user content. Distinguish items by stable identity in storage. Avoid a new panel or permanent instructions. Verify the recovered text, the original unsaved wording, and any same-title note in another notebook separately.

### Return to the sender

Hold a send pending. Move to another room and type there. Resolve the send and reopen both rooms from durable storage. The original message appears once in its destination. Its composer must no longer offer the sent draft. Keep the other roomâ€™s work. Repeat with a new draft in the original room that contains the very same text as the first. Matching text alone cannot identify the sent revision. A failed operation keeps the retryable payload separate from newer typing. Do not mark a queued operation delivered before confirmation.

### Read a selected part at a glance

At two camera angles, judge the scene with the tree out of sight. A small hue shift may blend into a similarly colored material. Use the rendererâ€™s selection pass or a contour of the visible selected region. Do not draw through other objects unless the product calls for it. Preserve the resting view. A color difference measurement can locate the change, but does not prove a user can identify it.

### Test the other writer

In tab A, disconnect and queue a unique message. In a tab opened before the send, type in another room. Open a fresh view, reconnect twice and look for one delivered message in A’s room, no copy elsewhere and the unsent draft in B’s room. Isolate transient navigation from durable records. A lock around a stale whole-workspace snapshot still loses changes. Read inside the transaction and apply only the intended operation. Preserve queued work after storage failure and show an honest pending state. Never imply background delivery without a supporting transport.

[Send keys in Zulip](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/configure-send-message-keys.mdx) illustrate configurable Enter behavior. [Draft settings in Mattermost](https://github.com/mattermost/mattermost/blob/337442fe8ea6eba5d8e7b5849a5e759d7b880c81/docs/main/end-user-guide/collaborate/send-messages.mdx) distinguish a draft in one view from a synchronized draft. Preserve the existing policy. Avoid storing confidential drafts where the app forbids it.

### Verify keyboard history

In editable prose with two identical phrases, accept the later proposal and type one word. The first undo removes the word. The next reverses the decision and restores the proposal at the correct occurrence. Redo both in order. Keep history local to its document. Preserve native editing, composition, selection and redo shortcuts, including the host’s platform conventions. Prefer an editor transaction with proposal metadata. A key listener alone cannot infer whether typing or a review action came last. Ignore shortcuts in unrelated inputs, during composition or when another handler has consumed them.

### Undo before typing

An accept or reject button can disappear while focused. Put the caret back in the affected passage as part of the same action. Use an existing toolbar or edit menu for a reversible touch action. Keep the resting page unchanged. Check the shortcut immediately, without clicking the editor first. Then type and undo twice. Redo twice. Verify the other proposal and earlier text survive, including duplicate phrases. Switch documents and check history isolation. Keep shortcuts scoped to their owner.

### Accept after a save

A save can replace document objects while a visible button still references the old proposal. Resolve its stable ID within the original document at action time. Recheck the current range, version and expected text. Stop on conflict. Commit text and proposal status atomically. Try prefixing the passage with a duplicate phrase. Accept once before autosave and once after it on fresh copies. Check that the intended occurrence alone changes, the right proposal closes and reload agrees. Repeat with rejection and keyboard undo.

### Inspect dense assemblies

A shaded pixel can combine colors from several faces. Keep part ownership discrete. With a scene graph, raycast current visible geometry and map each hit back to its part. In a software canvas renderer, fill a separate integer array at pixel centers using the same projection and draw order. Sample that array in its own coordinates, including after a resize. Compare neighboring owners to outline the visible selected region. Internal edges between faces of one part must stay invisible. Test five separated taps inside a thin component, then orbit and resize. Check both the object and the tree row.

### Preserve display resolution

Keep the visible color buffer at its original device pixel ratio, including after fullscreen, resize and display changes. A separate ownership mask may use CSS resolution. Convert offsets from the current canvas rectangle to the actual mask width and height before sampling. Scale an overlay into the same displayed coordinates. Test density 1 and 2. Compare initial sharpness, taps near edges and the visible silhouette.


## What happens after the user keeps typing?

For a composer, successful Send ends the old draft's editing history. A failed submission leaves the text and selection usable. A retry of an accepted revision must not send it twice. If the user has already started a different draft, an acknowledgement for the first one cannot erase it. Keep this behavior local to the conversation.

- Insert a short message as a single edit and send it. Insert a different draft. Undo to empty, then press Undo again. The first message must stay out of the composer. Redo should recover the second draft. Check the thread still contains exactly one sent message.
- Repeat with individual keystrokes. Count the Undo steps to empty. Allow that many Redo steps plus the extra Undo. Never infer success from an empty composer alone. Open a fresh tab after closing the old one and check the recovered text.
- Test text history in the document beside chat. Sending must not clear a document edit. Use the editor's history boundary or a fresh composer history for the accepted revision. Assigning an empty string to a reused control can leave old browser history reachable.

When the user restores a version containing multiple fields, record one transaction with the before and after values of all restored fields. Keep the logical field focused. Give the restored version its own editing history. Keep its future edits available when moving across the restore boundary. Capture the active field and selection before replacing an editor. Restore them when it is ready. Respect composition and the editor's normal Undo inside a field.

- Save both texts, revise them, move a 3D object and leave a chat draft. Restore the saved text and type a word. Undo once to remove the new word and again to recover both prior texts. Redo once to restore the saved pair and again to replay the word. The pose, draft and sent thread stay fixed at every step.
- Branch after Undo. A new edit invalidates the abandoned redo path. Avoid keeping obsolete drafts in hidden inputs indefinitely. Keep sensitive data out of diagnostics and use synthetic test text.



## Fine control of rotating parts

For an editable hinge, dial or screen, test whether a user can land on an adjacent degree with a short drag. A grip near a pivot can move by dozens of degrees in a few pixels. Keep normal dragging attached to the grabbed point. When fine control matters and Shift is free, let Shift-drag make small horizontal adjustments. Start around four CSS pixels per degree for whole-degree controls. Keep existing constraints and conventions. Leave camera orbit and selection shortcuts alone. Preserve an accessible numeric or arrow-key alternative for people without a modifier key.

Capture the initial pose once. Track an unrounded angle. Whenever Shift changes or the viewport resizes, anchor the next movement at the last pointer coordinates and current raw angle. When leaving precision mode, recompute the ray intersection before using another angle delta. A stationary pointer must keep the same pose. Clamp the displayed angle while retaining overshoot. One release makes at most one history entry.

Try a five-degree target, a larger turn and then a one-degree correction from two camera views. Reverse the path. Press and release Shift mid-drag, resize, switch browser tabs and release late. Verify cancellation preserves the old pose and redo stack. Check normal dragging, text selection and IME again.

In sandboxed previews, send editor values, selection and commands through a source-checked message channel. Test initial text, Send and Undo inside the actual preview. Direct access to a nested editor document can work outside the sandbox and fail inside it.


### Two tabs editing one project

For shared browser storage, write the changed field or part under its stable project and edition ID. A stale tab saving the whole project on blur or close can erase unrelated work. Update clean fields on external change without resetting another editor's caret, composition or history. Keep conflicting drafts recoverable. Scope Undo to the local change and check the touched revision before applying it. Keep an explicit edition restore atomic across its writing fields.

Open two tabs before typing. In the first, edit one field. In the second, change another field before Undo in the first tab. Redo and reopen. Repeat with the second edit between Undo and Redo. Close the tabs in each order. Compare both complete texts. A correct screen can hide a stale save on page exit.

For independent parts, hold an arrow through several repeats and release. Adjust another part in the second tab. One local Undo should reverse the held movement and preserve the other part. Redo and reopen. Check both values. Use existing controls.

For a shared 3D part, start dragging in one tab. Switch tabs and nudge that part with an arrow. Return and try three endings in fresh runs. Close without releasing, release in place, then move slightly before release. Check the angle on return, after movement, after release and on reopen. A stale drag can write on either event. Invalidate the interrupted gesture before releasing capture. Discard its preview and display the latest committed pose. Ignore late events from that gesture.

For local Undo of absolute poses, nudge a part, then move it away and back in a second tab. Compare Undo in the first tab with an idle second tab. The same angle can belong to a newer revision. Protect that revision while keeping an uncontested edit reversible. Respect explicit shared history or relative editing rules.


When two tabs edit the same target, syncing their Undo stacks can let one tab erase the other tab's last change. Sync the content. Keep each tab's commands private. Check the current revision before applying an inverse or Redo. For a shared paragraph use the editor's selective Undo if available. Otherwise, if the operation cannot be applied safely, leave newer text intact and explain why. Avoid replaying an older whole-field snapshot over a newer edit.

Test by adding a prefix, opening another tab and adding a suffix there. Undo in the first tab. Check that the suffix survives there, in the second tab and on reopening. Distinguish successfully undoing the prefix from leaving both changes intact. Repeat with a full replacement. Keep the existing design and interaction surfaces.


### Send in an embedded composer

When the composer lives inside a sandboxed frame, give Send a native button with type="button". Call the same send action on click and on the intended keyboard shortcut. A frame can allow scripts and block form submission before the submit handler runs. Keep the sandbox intact. Preserve ordinary multiline input and composition. Check both paths after reopening an unchanged draft. Require one message, an empty composer, and a fresh Undo history. Undoing the next draft must never restore the sent text.


### Opening a 3D editor

Check the starting camera with the actual initial object poses. Can a user recognize and grab each editable part directly, before moving the camera? A panel can be unobstructed but almost edge-on. Aim the first view toward the working faces, then test the smallest viewport and the split view. Preserve any specified view or meaningful orientation. If a narrow part must stay edge-on, offer a visible grip or a separate accessible control. Avoid expanding invisible hit areas over nearby objects or the orbit background.

Test one real drag per part from the opening view. Confirm that only the intended part changes and its readout agrees. Repeat after reset. Projected surface area is a diagnostic, not proof of ease of use.


### Standalone HTML startup and composer state

For a standalone app with a classic script, keep app-specific declarations in a local scope. An immediately invoked function expression (IIFE) prevents names such as top and location from colliding with browser globals. Keep event bindings in that scope and use addEventListener. Preserve an existing module boundary or intentional public API. Smoke-test the actual document, including the first render, console, one edit and one drag. A syntax check outside a browser can miss a collision.

When sending consumes a draft, the sent record and cleared composer can share a revision ID. Check the state transition too. After persisting the send, clear exactly the draft that was sent in both the storage model and the visible editor. A revision comparison alone may leave the sent text on screen. Preserve later typing. Check both click and keyboard, one local and one remote send, then Undo twice, Redo and reopen. Require one sent message, no stale text in the next draft, and no resurrection of the retired revision.


### Verify the result of opening a panel

Give inline SVG symbols unique IDs, including icons used by dynamically inserted rows. Keep their fragment references in sync. Test the rendered document for duplicate IDs. Click History and confirm a saved item opens. Switch to Chat and confirm the composer is visible, type into it, send and count the new messages. An active tab can still point at a hidden panel, with no console error. Preserve the existing visual layout.


### Recheck angle labels while moving

For existing overlays, measure the full badge and nearby protected areas in viewer coordinates. Include the title, subtitle, controls, instructions and other badges. Check phone, split and desktop widths at rest, after orbiting and after zooming. Text rectangles alone can miss an opaque badge obscuring the next line. Keep the current placement when clear. When blocked, choose a nearby clear position and connect it to the original projected anchor. Keep pointer handles usable. Avoid changing the camera, shrinking the model or adding a legend to solve a local collision. Check depth, offscreen anchors, performance and jitter as the view moves.

### Separate sensitivity from a resize jump

In fresh runs, grab the same visible point and move to the same angle. Keep holding. In one run resize the viewport. In the other keep it fixed. Record the angle before moving again, then move one pixel and reverse several pixels. A stationary cursor should not change the angle. Compare against ordinary pointer sensitivity. Avoid testing only at a mechanical stop. Recompute projection before rebasing the grab at the current pose. If continuity is impossible, roll back cleanly, preserve Redo and ignore the late release. Check Escape, release and reopen. Confirm sibling parts stayed put.

### Distinguish slow saving from no persistence

For a draft expected to persist, confirm one edit, make a second, immediately close and reopen twice. Repeat in a fresh copy with time for the normal save to finish. If both runs lose the edit, inspect draft identity, storage and the reopen path before changing debounce delays. An immediate-only loss suggests an unfinished write. Test ordinary closure separately from a crash. Use synthetic non-sensitive text. Respect intentionally ephemeral or private fields.


### When another tab sends during text composition

Use this check only for shared drafts. In one tab select the draft and start replacing it with an input method. Have a peer send the previously shared revision without moving focus. While composition is active, keep provisional text local and visible. Do not clear, send or interrupt it. Defer the matching acknowledgement until the composition outcome is known.

Try committing different text, canceling and immediately typing without clicking, and intentionally committing identical text as a new edit. Match acknowledgements by conversation and revision. An identical string can be a new draft. A late acknowledgement must leave newer text alone.

Check the caret and type without refocusing. Undo twice, Redo once, then reopen both tabs. Only the later draft should return. Verify one sent record. A cleared textarea can still have stale native history. Replacing an editor can silently drop focus. Exercise the actual input method and browser history as well as application state. Cover partial selections separately. Keep existing visuals.


### Inspect a detail without moving a part

In an orbitable 3D workspace where scale can change, test the wheel over visible geometry and between parts, before and after deliberately focusing the viewer. Keep ordinary page scrolling available outside the active viewer. Respect existing gestures, fixed-scale views, browser magnification and modifier shortcuts. A drag or a slider must not accidentally move the camera. Reuse the existing camera controls and keep the resting layout intact.

Bound the camera distance or orthographic scale. Zoom toward a stable inspection point, preserving the pivot. Reverse the wheel movement and verify the framing, projected labels and hit targets. Check both hinge angles, history and surrounding page position. An image difference alone could be the page sliding. Preserve usable keyboard and touch alternatives. During an object drag, defer camera changes or recompute the grab before accepting another movement.


### Keep a drag stable when the page moves

A canvas can move without resizing. During an object drag, scroll its page or ancestor, pause and move the pointer by one pixel. Reverse a few pixels. Compare with a fresh drag without scrolling. Test release and reopen separately from Escape and a late release.

For a rigid translation, express the previous and current client positions in the same current local coordinates. Account for any movement of the canvas origin in the stored grab offset before applying a ray or angular delta. A resize or a camera change can require a new projection. Rebase once per change and keep the sibling joint still. If tracking cannot continue, cancel cleanly without losing Redo. Do not disable page scrolling globally. Confirm normal scrolling and browser zoom after release.


### Check wheel modifiers separately

On a focused inspection surface, compare an ordinary wheel event with Ctrl+wheel and Command+wheel. Unless the brief assigns a specific binding, ignore modified events before canceling browser defaults or changing the camera. Preserve browser magnification and pinch gestures. Also check the page outside the viewer. Do not assume browser zoom actually occurred merely because an event was left alone. Test with physical devices when possible.

Keep an active object drag separate. If the page moves under the pointer, recompute the grip or cancel cleanly. Verify this even if the camera handler correctly ignores the wheel during manipulation.


### When a shared draft changes during a press

If drafts can sync while Send is held, capture the destination and draft revision when the press starts. If either changes before activation, cancel that send and keep the latest text available for a fresh action. Do not submit on pointerdown. Check the same intent inside an embedded editor and at commit. Keep normal Enter, Space and assistive activation working without requiring a pointer.

Test an idle tab visit and a draft replacement during a held press. If a valid click returns to Send with the same destination and revision, expect one copy unless focus loss intentionally cancels the action. Never send on focus return alone. Respect cancellation and release outside. Where supported, match pointer identity. Keep keyboard activation independent.

After a replacement, check for zero sends and the latest draft on reopening. A fresh click should send it once. Repeat ordinary click, Space and Enter on the button. Check the sent text as well as the count.

Repeat with the second tab changing the draft and then retyping the original words. Check the revision even when the text matches. If a remote update clears the pointer press record, a later pointer click must stop. Never substitute the current revision for a missing one. Preserve separate keyboard and assistive activation. Test an idle peer too, so canceling every interrupted click cannot mask the bug.

After a confirmed send, try a new draft by typing and by pasting. Undo twice, redo and reopen. Allow normal edit grouping but the sent words must never return to the draft. When replacing an emptied textarea, preserve labels, handlers and focus if it was focused. Leave newer typing, failed sends and pending composition intact.

For a jump-to-latest control, inspect the feed at phone and split widths with an expanded composer. If the button covers words, try putting it between the feed and the composer while visible. Compare reading space, scroll position and the same messages before and after. Keep the draft when jumping. Do not introduce an extra control just to meet this check.
