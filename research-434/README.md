# Poolside · can Undo erase the other tab’s work?

[Plain vs 2.18.13](http://127.0.0.1:48731/434/Review) · [2.18.12 vs 2.18.13](http://127.0.0.1:48731/434/Revision) · [Matched local Undo experiment](http://127.0.0.1:48731/435/Review)

Type Mint at the start of the description. Open Link tab. Add Amber at the end there. Return to the first tab, click in the description and press Ctrl+Z once. Check which edit remains. Repeat with a chat draft or a single backrest. Replay includes each trial with and without Undo. Full screen preserves edits. New tab starts fresh. Submit saves votes locally. The designs are reused from 432 and may be familiar.

## Results

Seventy-two native runs across twelve frozen builds. The second tab inherited the first change in all 36 matched pairs. The table reports how often the newer change was still current on reopening. Each cell gives the number after waiting and then after pressing Undo, out of four builds.

| Newer edit | Plain | 2.18.12 | 2.18.13 |
|---|---|---|---|
| Same paragraph | 3 → 0 | 4 → 0 | 4 → 2 |
| Same unsent draft | 3 → 0 | 4 → 3 | 4 → 3 |
| Same backrest angle | 3 → 3 | 4 → 0 | 4 → 3 |

The independent-edit results in 432 did not transfer fully. In the revised group all four builds displayed the newer paragraph in tab 1. Two reverted the other tab’s edit. The other two left both edits in place. None of the twelve removed just the first tab’s prefix while keeping the suffix. The second revised Sol build reverted the newer change in all three modes. The first revised Astra build did so only in the description.

Control results need care. One plain Astra build reverted to older state even without Undo. The three surviving control angles do not establish functional Undo. No plain build displayed the other tab’s updated angle when returning. The first revised Sol chat draft also remained stale in the first tab but reopened correctly. A missing edit in the current view does not prove permanent loss. The expected behavior here is per-tab Undo, not a deliberately shared global history.

The [matched prototype](../research-435/README.md) demonstrates selective Undo for separated plain text changes. [Candidate 2.18.14](../research-436/README.md) changes the automatic cue without increasing length. Neither is part of these scores.

## Evidence

See [protocol](protocol.md) and [per-build scores](scores.csv). Each wait trial and Undo trial starts in a separate offline browser context. The comparison includes only runs with matching starting, first and second values. The score script checks source fingerprints, browser errors, foreground visibility, screenshot hashes and manipulation of the intended control. Screen-left maps to the second angle in the second revised Sol build. Linked practice storage is simulated. One preview guard from 432 remains in place for the first prior Astra app. Native runs use the original HTML.

With adjacent 432 available, run run.py separately with control, prior and nudge. Then run score.py and review434.py in a fresh copy. Use steps.py with and without Revision, ballot_test.py and verify.py. The ballot test uses a temporary database.

[Gallery verification](verified.json) covered 1,536 image and caption checks across desktop and phone widths. All 16 desktop sides retained an edit in fullscreen and opened an independent copy without it. Partial Submit, update, persistence, retry and new ballots passed in each gallery.
