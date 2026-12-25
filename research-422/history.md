## What happens after the user keeps typing?

For a composer, successful Send ends the old draft's editing history. A failed submission leaves the text and selection usable. A retry of an accepted revision must not send it twice. If the user has already started a different draft, an acknowledgement for the first one cannot erase it. Keep this behavior local to the conversation.

- Insert a short message as a single edit and send it. Insert a different draft. Undo to empty, then press Undo again. The first message must stay out of the composer. Redo should recover the second draft. Check the thread still contains exactly one sent message.
- Repeat with individual keystrokes. Count the Undo steps to empty. Allow that many Redo steps plus the extra Undo. Never infer success from an empty composer alone. Open a fresh tab after closing the old one and check the recovered text.
- Test text history in the document beside chat. Sending must not clear a document edit. Use the editor's history boundary or a fresh composer history for the accepted revision. Assigning an empty string to a reused control can leave old browser history reachable.

When the user restores a version containing multiple fields, record one transaction with the before and after values of all restored fields. Keep the logical field focused. Give the restored version its own editing history. Keep its future edits available when moving across the restore boundary. Capture the active field and selection before replacing an editor. Restore them when it is ready. Respect composition and the editor's normal Undo inside a field.

- Save both texts, revise them, move a 3D object and leave a chat draft. Restore the saved text and type a word. Undo once to remove the new word and again to recover both prior texts. Redo once to restore the saved pair and again to replay the word. The pose, draft and sent thread stay fixed at every step.
- Branch after Undo. A new edit invalidates the abandoned redo path. Avoid keeping obsolete drafts in hidden inputs indefinitely. Keep sensitive data out of diagnostics and use synthetic test text.

