# Poolside · selective Undo in a shared paragraph

[Try the matched pair](http://127.0.0.1:48731/435/Review). Add a word to the beginning of the description, then choose Link tab. Add something at the end in the linked tab. Return to the first editor and press Ctrl+Z. Check which word disappears in both tabs. Try Ctrl+Shift+Z. Replay includes the opposite order and replacing the entire paragraph.

## Result

The original first revised Astra output from 432 synchronizes writing and a shared snapshot stack. Undo in the first tab removes the second tab’s addition. The matched prototype keeps a private stack for each tab, project, edition and field. When the current value changes elsewhere, it tries to apply each local inverse to the latest text at the corresponding position. It stops at overlapping or touching edits. The model output is unchanged in the source study. This comparison is a hand-edited demonstration.

| Later action in tab 2 | After Undo in tab 1, original | After Undo in tab 1, prototype |
|---|---|---|
| Add suffix after a local prefix | Prefix retained, suffix gone | Prefix gone, suffix retained |
| Add prefix before a local suffix | Suffix retained, prefix gone | Suffix gone, prefix retained |
| Replace everything | Reverted to first tab’s draft | Replacement retained |

All three prototype traces preserved the intended text in the second tab, after Redo, and on reopening following a second Undo. The live linked preview also reproduced the first sequence on both sides. A separate regression saved an edition, edited both fields, changed one backrest, sent one message, started a new draft, restored the edition, typed and used Undo twice and Redo twice. Both fields matched the expected versions. The angle, message and unsent draft stayed intact.

## Scope

This prototype handles separated changes within a plain text field. It infers one contiguous difference from snapshots. Repeated text, multiple intervening edits and simultaneous writes can make the intended range ambiguous. The history lives only in an open tab. The protected operation is field Undo. Concurrent edition restores, rich text editing and server reconciliation are outside this demonstration. The small example does not establish full collaborative editing correctness.

Use make.py, exercise.py, regression.py and review.py with adjacent 432. With the local review hub running, run linked.py, verify.py and ../research-428/responsive_full.py 435. Both desktop and phone widths passed fullscreen, independent tabs and all 132 replay-image comparisons.
