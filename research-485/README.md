# Two live documents

[Plain vs automatic](http://127.0.0.1:48731/485/Review) · [Older vs revised](http://127.0.0.1:48731/485/Revision)

Try Link tab to share practice data with one side. Full screen preserves the running app. New tab starts from scratch. Replay tests shows both edit orders and both ways of closing the original tabs. Use Submit to save locally.

## Why inspect a fresh visit?

Across 48 browser trials, every app returned focus, showed the expected text, undid the wall edit and redid it. Yet all four plain apps lost one field every time. Both fields survived every trial in all eight assisted apps.

| Trials retaining both complete texts | Plain | 2.18.25 | 2.18.26 |
|---|---:|---:|---:|
| Close the notes tab first | 0/8 | 8/8 | 8/8 |
| Close the wall tab first | 0/8 | 8/8 | 8/8 |

The plain Astra apps kept the text of whichever tab closed last. Both plain Sol apps kept the wall text in both orders. Read-only storage checks during a separate notes-first repeat detected the wall prefix alone after typing in tab one, the notes prefix alone after the second tab wrote, and the wall prefix alone after Redo. On closing the notes tab, the notes prefix returned in the two plain Astra apps before disappearing on closing the wall tab. This is consistent with competing whole-project snapshots. These marker checks describe the synthetic apps and do not generalize to arbitrary storage formats.

## Procedure

Reuse the twelve frozen apps from study 483 with no new generation. Open two tabs before editing. In the first, prefix the wall text. In the second, prefix production notes either before or after Undo in the first. Return without clicking back into the editor. Finish the Undo and Redo sequence. Close the two tabs, then reopen and compare both full fields to their initial texts with the prefixes added. The reversed closing order was added after inspecting the first failures. Each of the four paths ran once per app. The 48 trials are repeated measures on 12 builds of one brief.

Run motion.py and reverse.py from here with study 483 alongside. Run score.py to check the 432 recorded screenshots and produce results.csv. diagnostic.py separately checks the plain apps using read-only searches for the two markers in their browser storage. Replay images are from real browser tabs in desktop Edge. Linked previews simulate storage. Do not infer visual preference from these results.

