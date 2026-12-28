# Continuity checks

## Editor recovery

In prose editors, let Tab and Shift+Tab reach nearby controls without changing text. If indentation owns Tab, provide a discoverable keyboard exit. Check visible focus, activate Save and Restore with keys and verify the next edit lands in the document.

When restore replaces text, use one native history transaction. Restoring the same content twice must still take one Undo. Offer **Undo restore** in the existing status area only while that history step is next. Hide it on new typing so a stale action cannot undo later work. Preserve native Undo and Redo. Keep the resting layout unchanged.

Distinguish a saved checkpoint from the current draft. Update the accessible status on divergence, recovery and failure. Try saving with storage blocked. Report the failed operation accurately. Where draft retention is allowed, test recovery after another refresh in the same tab. Limit retained text to the authorized document and session, discard obsolete recovery data and respect privacy settings.

## Conversations

Draft survival and destination are separate checks. Write different text in two conversations. Reload the second. Resolve its authorized route before defaulting to the first room. Check the header, selected channel, draft and outgoing destination together. If access changed, keep the old text private and make the fallback clear. Repeat on a phone with the channel list collapsed.

Mark the current channel in navigation. Give the composer and Send control names that identify the destination. On keyboard entry, move focus to the room heading for reading or to the composer for writing. Avoid stealing focus on background updates. Where the list shows pending work, expose a short draft status visually and as an accessible description. Keep private text out of the indicator. Clear it when no unsent draft remains.

On a phone, keep the current destination discernible even when navigation collapses. Check the number of steps to switch repeatedly. If opening a channel picker interrupts writing, close it with Escape and a visible cancel action. Keep the draft and return focus to the opener.

Use Shift+Enter in a multiline composer. Check the visible line break after sending. Try both the composer shortcut and the focused Send button. If activation disables that button, move focus back to the same composer before it is lost. Never steal focus back on a late response. Verify the first character of the next draft. Reload after sending. Check that only the sent revision cleared and the other draft survived. For persistent history, verify one visible copy in the intended thread and none in the other room. Reconcile with the authorized history source and respect expiration. Avoid copying private messages into browser storage to pass a reload test. A same-tab demo can test continuity. Verify delivery separately.

When a conversation shares a workspace with another editor, save only the fields that changed. Preserve the live composer, selection and per-conversation history across unrelated saves. A full rerender can keep visible text while losing Undo. Avoid resetting an unchanged input value.

Type an unsent phrase. Open a sibling editor and save unchanged. Undo in chat should clear just the phrase and Redo should restore it exactly once. Repeat after editing the sibling. Then undo the phrase first, edit the sibling, and redo in chat. Verify the other edit survives, the chat stays private and the restored draft reopens in the right conversation where persistence is expected. Never restore a draft that was successfully sent.

For mixed-direction web chat, keep the app layout stable. Set dir=auto on the composer and each message body separately. Keep timestamps and sender names outside that body. Use unicode-bidi:plaintext on multiline bodies so each paragraph can choose direction. Preserve line breaks. Try an Arabic question followed by an English sentence on a new line. Check both punctuation marks after editing, switching rooms, sending and reopening. Also try an initial emoji and a Latin mention. Isolate generated mention chips. Preserve the user's literal text.

Send offline. Open a second tab before starting the next draft in the first. Reconnect in the second. Return to the writer, close it first, then close the other tab and reopen. Check for one delivered copy and the new private draft in the right project. Repeat with browser Back. On return, reconcile current storage with unsaved edits before writing. A delivery acknowledgement belongs to its queued message ID and must leave later drafts alone.

An offline message becomes queued when the outbox accepts the local write. Remove that revision from editable drafts then, even while delivery is pending. Keep queued messages visible in the transcript. Force a failed write, retry, type a new sentence immediately, reconnect twice, and verify one delivery with the new text still private. Sending identical text deliberately later should produce a second message.

For a local outbox, persist the submitted revision and give the user an empty focused composer before waiting for delivery. Keep the original if storage fails. Hold delivery pending, type another sentence, then resume delivery. Verify one outgoing message and exactly the new draft. Repeat after reconnect. Never delay the local handoff just to simulate network latency.

If sending replaces the composer, mark the old input inactive before detaching it. Ignore its late blur saves. Keep normal draft saves on ordinary focus changes. Send, then type immediately. Check that the next draft starts empty, accepts only the new text and stays separate after Undo, reconnect and reopen. Preserve the original on failed sends.

With a keyboard, click Send and immediately type another sentence. Check the very first character. When the composer owns focus, let it accept the next draft before waiting on storage or delivery. Retain the outgoing revision until success. During a delayed send, move to another field. Completion must leave that field focused. On failure keep both the failed revision and any newer typing recoverable. Avoid forcing a mobile keyboard open.

Select a word in the document. Type in chat in another tab of the same project. Return and replace the word without clicking. Undo, redo, save, close both tabs and reopen. Verify the complete document and the unsent chat independently. Repeat with the second tab idle. Reverse the close order and check both fields again. If the surviving edit changes, inspect writes from the last tab to close. Skip clean fields on pagehide, even during a final save. Keep the editor mounted when a different field changes. An intact selection or a working Undo stack does not prove that both fields survived.

Open the same item in two tabs. Edit its description in one and draft a message in the other. Save the description, close both tabs in each order, then reopen and inspect both fields. A whole-record save from an older tab can erase an unrelated draft. Update only changed fields against current storage. With explicit Save, keep recoverable unfinished work separate from the published value. Offer Resume only when needed and safe to store. Respect Cancel and deliberate discard.

Compose a reply with a file, switch to another thread and type again. Return. Check the visible name, original attachment and reply destination together. Send, switch before completion and fail the first request. Preserve subsequent drafts. Keep files out of persistent storage unless a safe persistence model exists.

In the middle of a long conversation, load older messages. Measure the same visible row relative to the scroll container before and after insertion. Keep layout stable as attachments load. Use a jump to unread or latest for activity below. For duplicate messages, follow the quoted ID, fetch surrounding rows and offer return to the exact trigger. At short heights let only the history scroll and keep the send action reachable when the keyboard opens.

## Interactive scenes

While holding an object still, move the canvas down one header height without resizing it. Release without moving, then repeat with a tiny horizontal motion. A resize observer alone misses a position change. Compare the current canvas rectangle with the previous one on both pointermove and pointerup. For a translated canvas with a fixed camera, remap the last client point to the ground and add the ground difference to the grab anchor before applying the latest pointer motion. Keep the initial pose for Escape and Undo. If you cancel instead, confirm Redo survives and the next drag works.

Narrow the viewport or open a sidebar while dragging. First release without moving. Repeat with a two-pixel move before release. A changed viewport can invalidate the pointer offset even when no pointermove fires. Check both paths. Preserve the world pose by mapping the previous client point through the updated canvas bounds and camera, recomputing its offset to the current preview, then applying the new point. Keep the original Undo snapshot. If the projection is unavailable or strict pointer alignment is essential, cancel and restore without committing. Test Escape, Undo and Redo. Keep resizing alone out of object history.

For labels tied to objects, orbit until two pieces line up on a small screen. Reserve space for the selected item and any drag readout. Try nearby positions above and beside the object, accounting for other badges and projected geometry. Use a short leader line when the association is ambiguous. Hide a secondary badge only if an alternate way to select the item remains. Test a click at its new centre and at the vacated spot. Count how many labels remain visible alongside overlap counts.

At 568 by 320 and a second short landscape size, try selecting the middle of each visible object. Check which element actually receives the click. A camera strip can intercept a visible target. Reflow existing controls into free space, then resize the canvas and update picking together. With an object focused, press Right and check only that object moves. Repeat after orbiting.

Verify actual geometry is visible before scoring input. An empty canvas can still receive clicks and show coordinates in a list. For WebGL inspect shader compile and link errors before claiming a device is unsupported. Click the visible middle of a piece in the initial and side views. Assert that only its coordinates change after a small drag. For custom projection, check that projecting a floor point and unprojecting its screen position returns the same point after resize. Select one item, Tab to a different item and press Right. Only the focused item should move. Focus a camera preset and press Right again. No furniture should move and Undo should still reverse the previous edit.

After a piece click, inspect the actual keydown target. Preventing the default pointerdown can leave focus on the page body. Focus the canvas or a matching item control without scrolling. Accept movement from both the canvas and the focused inventory button. When Tab reaches a different piece, target that row. Keep editable fields and camera controls independent. Test Right, Undo and Redo by each path.

When the floor projection is valid, preserve the preview through a layout change. Keep the original pose separately for history. A safe cancellation protects the previous state but discards the gesture. Shift the canvas twice in opposite directions and compare after each small movement with an unchanged page.

Try arrows after selecting the same item through the list and directly on the canvas. For a new editor, a piece click can target the piece while a background click targets camera controls. Make the active target clear. Preserve an established camera mapping in an existing app and keep an accessible path to object movement.

Orbit and zoom until the lightest and darkest parts of the scene pass under any fixed instructions, dimensions or camera labels. Check the initial view and presets separately. Compare the foreground with what actually appears behind each line. Try moving the text to a stable area in the existing design or adjusting its existing backing. Preserve the layout and avoid adding a new panel just for this check.

For scenes that save positions, hold Right through three repeats. Move focus outside the scene and release there. Return and reload before touching anything else. The last completed keyboard adjustment should survive even if the scene never received keyup. Commit the active keyboard group once on focus loss using its original object ID. Keep unfinished pointer previews out of that save. Repeat with a separate tap and undo twice to check the two history entries.

Hold an arrow while another object is selected by pointer. Test both clicking its list row and dragging it. Repeat the held key during the gesture and after the drop, before keyup. Never let those repeats move the new target. End the previous keyboard group at the change of focus or selection. Handle only a repeat of the active key on its original target. Release, then press again and confirm the new target moves once. Leave text selection and list navigation intact.

Nudge one object with an arrow and undo. Drag a different object and press Escape. Repeat with focus leaving the viewer and with pointer capture lost before release. Redo should move only the first object. Then finish a real drag. That new edit should replace the previous redo path. Compare coordinates at release and after reload where persistence is supported.

Try a drag, cancel the pointer and continue moving. The camera should stop and the next drag should work. When two pointers become one, rebase the gesture. Never trap ordinary page scrolling. Provide a discoverable control alternative to gestures.

Capture initial view state by value. Pan off center, orbit, zoom and reset. Compare projected landmarks at the original size. Preserve selections and metadata. Reframe only when appropriate for a new model.

Type in a nested input and test unmodified F on the viewer separately. Compare the visible fullscreen action to the shortcut, including browser exit and rejection. Keep controls inside the fullscreen wrapper. Recheck aspect and pointer coordinates after resizing. A distinct presentation or focus mode may intentionally leave the browser windowed.

### Preserve established keyboard behavior

Use the existing composer setting, visible hint and handler. Check the same keys before and after narrowing the window. If Enter creates a line and Ctrl or Cmd plus Enter sends, retain both paths. Simulate a composing keystroke and a 229 event. Verify that neither sends. Avoid adding preferences or reminders to the resting design.

### Competing saves

Open a second editor before saving. Add text at the start in the first tab, save and type a chat draft. Return to the second tab and append text. A clean editor should see the latest version. Focus alone does not imply an unsaved edit. Track the revision and compare the field against its last synchronized contents. After another tab saves a direct successor or sends a shared draft, reconcile a clean field on storage events and on return. Preserve a still-valid selection and its direction. Do not transfer focus between windows. Retire the previous revision from local Undo and Redo. When another tab sends a shared draft, apply the local send history reset in every clean composer that adopts the change. A queued send can clear the draft before its final receipt arrives. Changing the textarea value alone can leave stale native redo history. If necessary replace and rebind the input inside its existing frame, preserving focus only if active. Test Undo twice and Redo twice after typing a new message without clicking. Reopen and verify one sent copy and only the new draft. Defer replacement during composition and keep divergent edits recoverable. Verify by returning to the stale tab, pressing Undo and Redo and reopening both fields. For a dirty one preserve both edits or surface the conflict. Undo and redo locally, close both tabs in reverse order, then reopen. Check the entire document and unsent draft. Compare with opening the second editor after saving.

Open the same record twice. Type at opposite ends before either autosave finishes. Repeat in reverse order. Close both and reopen. Check that both edits survive. Repeat with competing replacements of the same word. Within a transaction or shared lock compare the saved revision to the edit base. Preserve incompatible work as an accessible recovered copy or let the user resolve it before closing. Avoid guessing when anchors or rich text ranges are ambiguous. A warning alone cannot recover the text. A failed write must leave an editable draft and an honest save state. Retry without duplicating the copy.

### A preview is not a restore action

A normal Save updates the active version. Persist the saved revision per record and field. Choosing a different version changes state even when the text is unchanged. On explicit Save, persist its revision ID before skipping a redundant text write. On fresh open, prefer that ID among current versions over the newest timestamp. Ignore a missing or superseded ID. Keep unsaved edits recoverable. After sending one of two conflicting chat drafts, start with an empty composer. Keep the other draft available by explicit choice. Never append new typing to it automatically. Send the older version, immediately type a short second message, undo and redo the typing, then send. Verify the transcript contains those two messages exactly once and no text from the unused draft. Reopen and recover that draft separately. Test by choosing the older draft, saving without typing, closing all tabs and reopening. Check that the newer alternative is still selectable. A per-tab preview can expire. Open the record in a fresh tab and verify the exact saved text before touching the version picker. A stale tab losing focus must never replace that choice. Keep the picker hidden when there is no conflict. Only an explicit conflict decision can discard an alternative. Keep the choice next to the affected field while versions differ. Preview each in full and let the user keep or combine them. Check the versions again before resolving. A newer edit from another tab must remain available.

Start composing a change in one tab. Save a different change to the same text in another tab. Finish the first change, click Save, close both and reopen. Select the other version through the UI. For a message check that Send posts the selected version once. For a document save it, reopen and compare the entire text. Storage keys alone cannot show that the user can recover their work.

Change the same sentence differently in two tabs. Save in either order. Close both. Record which text the primary document opens with. Open the competing version from the app and inspect its text. Close without editing and open the primary document again. Verify that viewing history did not replace the primary text or create another version. Test restoring separately and offer a route back to the pre-restore state.

### Verify access after a restart

Repeat conflicting writes in both orders. Give each version a distinct phrase. Close every tab and find each phrase using only the app. A saved copy needs a way back in even when the warning has disappeared. Use an existing history menu or a contextual link when a copy exists. Check storage separately if a phrase is missing. If both exist, check the navigation. If a write disappeared, inspect how the app serializes the full read, comparison and write.

### Preserve fitted views through layout changes

Fit the model, orbit, then narrow the viewport or open a sidebar. Check an edge part and tap its new position. Verify the highlighted geometry and list row. Recalculate fitted bounds with the actual drawing area. Preserve intentional manual zoom and pan. An explicit Fit should bring everything visible back into view.
