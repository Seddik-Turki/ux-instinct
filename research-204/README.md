# The first keystroke after Send

Study 200, first assisted Astra build. The initial offline test lost one letter. Of four immediate follow-up attempts one lost the initial N. The keydown reached the body before focus returned to the draft. Four attempts with 120 ms before typing passed. See [timing traces](../research-200/sendtiming.json).

In a separate fixture timing.py holds the generated app's local Web Locks request until the test types, changes focus or simulates a failure. Apply the same delay to the original and a diagnostic copy. The copy gives the next draft focus at submission, retains the captured revision separately and removes the asynchronous refocus. Each row ran twice in a clean Edge context.

| Action during pending send | Original | Copy |
|---|---:|---:|
| Type next draft | 0/2 | 2/2 |
| Move to description | 0/2 | 2/2 |
| Fail, no new typing | 2/2 | 2/2 |
| Fail while typing | 0/2 | 2/2 |

These checks cover the visible draft or active field immediately after completion and the number of posted copies. The last case requires the new text to remain visible. It does not establish recovery of the older failed draft on reopen or native undo isolation. Never replace a production editor from this fixture. No fixture or modified HTML entered the scored comparisons.

## Separate dispatch delay in study 203

The first corrected Astra build posts the requested revision to a child editor. In late.py only the command dispatch in a diagnostic copy is delayed by 400 ms. Both immediate inputs arrived ahead of the command. The visible draft combined both messages and nothing was posted. Both inputs sent after 600 ms arrived after the command and passed. Eight instrumented checks on the unmodified app all passed. Inspect late-order.json and ../research-203/sendorder.json. Preserve the exact requested revision when submitting and accept subsequent input into a separate draft. Do not silently send the newer text. This was a different build and mechanism from the focus experiment.
