# Switchboard · Shared chat drafts

[Plain vs 2.18.29](http://127.0.0.1:48731/495/Review) · [2.18.28 vs 2.18.29](http://127.0.0.1:48731/495/Revision) · [Plain vs 2.18.28](http://127.0.0.1:48731/499/Review)

Judge design first. Full screen preserves the running app. New tab opens an isolated copy. Use Replay tests to step through a recorded interruption. Submit saves answers on this computer. The same builds recur across pages. Treat subsequent votes as familiar comparisons.

Two generations per model per condition on Astra 6.3 and Sol 6.2. The host automatically attached inline hook output from the frozen candidate. No optional docs or design skill. These small samples test behavior in one synthetic product, without measuring voluntary skill discovery or user preference.

| Builds out of four | Plain | 2.18.28 | 2.18.29 |
|---|---:|---:|---:|
| Click, Enter and Space on Send | 4 | 4 | 4 |
| Unchanged draft sent once after returning | 4 | 4 | 0 |
| Replacement kept unsent, then sent on fresh click | 0 | 4 | 4 |
| Same words retyped, kept unsent, then sent on fresh click | 0 | 4 | 4 |
| All three outcomes twice | 0 | 4 | 0 |
| All three twice with every click observed on Send | 0 | 3 | 0 |
| Long message fit at both 390 and 680 pixels | 4 | 3 | 4 |
| Sent text returned after Redo, single insert | 4 | 4 | 4 |
| Sent text returned after Redo, individual keys | 0 | 1 | 1 |
| Median output tokens | 17,037 | 16,541 | 17,601 |
| Added characters | 0 | 632 | 791 |

In all 72 original trials, both tabs saw the expected draft. Every plain build sent the replacement on release and sent the original after the second tab retyped it. Neither assisted version did. The strict protocol also requires observing a trusted click on Send. One 2.18.28 build recorded a pointer release without that click on both changed paths. The draft still survived reopening and sent once on fresh activation. That is a missing event prerequisite, not an accidental send.

All four 2.18.29 builds clear the press on blur. They kept the draft after an idle switch even when a trusted click arrived. Cancelling on focus loss can be intentional. The protocol requires an unchanged send, so the distinction matters. A post hoc control repeated all three paths once per build with the original window focused. The runner selected text in the background tab and used browser input. It checked for trusted hidden-tab edits, no focus loss and no visibility change on the sender. All four 2.18.29 apps sent unchanged drafts and blocked both changed drafts. 2.18.28 produced the same outcomes, with the same missing click in one build. There is no demonstrated gain from replacing 2.18.28 here.

## History and layout

The single-insertion test uses keyboard.insert_text. It is not an OS clipboard test. After two Undo operations and one Redo, all twelve composers held the sent text twice, including after reopening. The transcript still contained just one sent copy. Individual key input, added as an exploratory check, reproduced the failure in two apps. The other ten restored only a prefix of the new draft, consistent with per-edit grouping. None restored the whole new draft in one Redo. See history.csv for exact states. Study 496 prepares a separate candidate.

The opening layout check found no page overflow. All raw intersection flags matched the same label, owner and baseline. A spot check of the mobile screenshot with three flags showed ellipses. This is not a general guarantee of legibility. Study 497 separates duplicate text-node rectangles in the detector.

## Verification

Run inspect_builds.py, layout_check.py, evidence.py, front_evidence.py, history_audit.py and summary.py. results.csv contains the original trials. foreground.csv contains the additional control. scores.csv uses strict event and whole-draft history criteria. verify.py checks both saved pages against their captures and browser logs. Each page contains four pairs with 113 states per app. The 499 page reuses the same evidence.

