# Editing notes alongside chat

Use when a document editor and an independent message draft are open together. A shared document with one collaborative history may intentionally use a different model.

Keep undo and redo local to the focused field, room and draft revision. An empty stack does nothing. A new message starts fresh after sending. A local edit clears only that field’s redo branch. Keep grouping, selection and committed input intact. Leave composition alone until it finishes.

Check both the keyboard and the browser editing command. Type in notes, then chat. Focus notes, undo notes, undo chat and redo in the same order. Watch both fields and the cursor after each step. Repeat with empty notes history, after switching rooms and after sending. Reopen to check persistence.

A browser history event can target the last edited field while a different one has focus. Verify ownership before applying it. Canceling an undo event can prevent the browser from offering redo. A keyboard shortcut test alone misses this.

Prefer the editor’s existing history facilities. For independent editing documents already supported by the architecture, test native isolation. Introducing a frame adds focus, sizing, accessibility and persistence risks. Keep labels and keyboard traversal usable, guard message ownership, exclude preedit and check reload immediately after typing. Preserve the design and avoid new controls unless the workflow needs them.
