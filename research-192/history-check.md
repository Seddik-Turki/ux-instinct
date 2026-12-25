# Undo after switching conversations or documents

Use this check when a single editor surface is reused for multiple destinations. Keep it in the test suite so the default generation prompt stays short.

1. Put a private marker into the first conversation. Switch immediately and type a different marker in the second.
2. Undo until the second draft is empty. Undo once more. Verify the first draft does not appear in the second and focus stays put.
3. Redo to the end. Read the full text and check the active conversation. A working Undo can still leave a broken Redo.
4. Return to the first conversation, then close and reopen. Check the editable draft in both places and make sure neither marker was sent.
5. Repeat using the browser's own edit commands. Run both a single insertion and ordinary typing. Count the actual edit groups for the latter.
6. Repeat with two documents containing distinct starting prose. Save explicitly if the product requires it. Compare the entire document against its own baseline.

Preserve native selection and composition. Bind each history to the destination and field, including an empty stack. When switching, flush committed input for the departing destination and avoid carrying a reused editor's private undo stack to another destination. A keyboard handler alone can miss browser editing commands. Check the real app before trusting an embedded preview.

Evidence in round 192 comes from 12 synthetic apps in one festival workflow. Two undos exhausted the single-insertion history but did not always exhaust character-by-character history. The extra boundary.py test counts groups adaptively and checks an extra Undo at empty. Do not treat a difference in native undo grouping as a data leak.
