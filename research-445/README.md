# Isolating startup errors and stale drafts

[Open the interactive comparison](http://127.0.0.1:48731/445/Review). Use Full screen for the current session or New tab for a fresh copy. Try typing a short message, sending it and starting a second message. Inspect the captured sequences for reopen and two-tab cases.

Two original apps failed at startup with declarations of top (Wings, 437) and location (Sunyard, 442). startup.py checks source hashes and isolates the main script in a function in temporary study copies. Both copies started at 390, 680 and 1280 pixels. interact.py checks editing, sending, dragging and reopening. The original study scores stay unchanged.

Both sides of the comparison have the same startup repair. One side also refreshes chat when the stored draft value changes despite an unchanged revision. repeat.py runs four paths on each side in Edge. Click and Enter follow a closed tab. Two other paths send from a second tab, with or without further typing there. Each path delivered one copy. In all four paths the old implementation left the sent text in the next draft after reopening. The value check removed that prefix in all four and retained the new text. The three paths exercising Undo twice and Redo restored only the next draft with the fix.

This isolates a bug in one app. It does not establish how often it occurs or address concurrent unsaved keystrokes in general. comparison.py builds the gallery and verify.py checks its controls and replays at two widths.
