# Wings · Local Undo and newer edits

[Plain vs 2.18.14](http://127.0.0.1:48731/437/Review) · [2.18.13 vs 2.18.14](http://127.0.0.1:48731/437/Revision)

Rate design first if you want to keep that judgment separate. Full screen shows the current app and keeps your edits. Esc returns. New tab opens a fresh copy. Link tab shares one side's temporary practice data. Replay tests shows the original browser trials. Submit votes saves ratings locally. The separate HTML files include fullscreen but use their own browser storage.

## Findings

All four revised builds kept the later change in all three situations. The earlier guidance did so in one build. **No guided build selectively removed only the earlier typing** in either the programme or the chat trial. Keeping both edits was the most common safe response. The new guidance explicitly permits stopping. Preservation and successful selective Undo are distinct outcomes.

| Experiment | Plain | 2.18.13 | 2.18.14 |
|---|---:|---:|---:|
| Apps that started | 3/4 | 4/4 | 4/4 |
| Later change survived waiting and reopening | 3/9 | 12/12 | 12/12 |
| Later change survived Undo and reopening | 1/9 | 3/12 | 12/12 |
| Later change lost after Undo when waiting preserved it | 2/3 | 9/12 | 0/12 |
| Removed only earlier typing, two text fields | 0/6 | 0/8 | 0/8 |
| Both independent writing edits persisted | 0/3 | 4/4 | 4/4 |
| Both writing edits, panel and sent message persisted | 0/3 | 4/4 | 3/4 |
| Cross-tab send, subsequent draft, Undo and Redo | 0/3 | 4/4 | 3/4 |
| Two panel changes with local Undo, Redo and reopen | 0/3 | 2/4 | 4/4 |
| Arrow tap and held repeat grouped for Undo in at least one direction | 0/3 | 4/4 | 4/4 |
| Escape cancelled drag through late release and reload | 0/3 | 4/4 | 4/4 |
| Tab switch cancelled drag through late release and reload | 0/3 | 4/4 | 4/4 |
| Restored edition, typed, two Undos and two Redos | 0/3 | 3/4 | 4/4 |

Three situations per running build target the programme introduction, unsent draft and first hinged panel. Two tabs edit the same target. The second inherits the first change before appending text or changing the angle again. The first tab regains focus. Compare waiting and Ctrl+Z in independent contexts, checking both views and the reopened value. Each trial pair matched on starting, first and later values. The plain builds did not display the later edit in the first view before Undo. Six losses also occurred when waiting, so they cannot be attributed to Ctrl+Z. These related trials within an app are not independent observations.

One plain Sol app declared a global constant named top and failed to start in Edge at all three widths. Its original is included, with the failed startup shown in Replay and interaction steps marked unavailable. One revised Sol app did not send by click. Enter worked. The click counts as a failure in both mixed and cross-tab chat tasks. A [separate follow-up](../research-438/README.md) tests both inputs after a draft is reopened. The [matched fix](../research-439/README.md) is outside this benchmark. The edition cycle scores the writing only. The revised build with the failed Send also missed the independent message check during that cycle.

## Scope and verification

The frozen plan used a single synthetic theatre brief with two runs per condition on GPT-6.3 Astra and GPT-6.2 Sol. Twelve independent outputs, no rerolls or additional design skills. The brief described product features without specifying Undo, keyboard behavior or interruption handling. The harness ran the inline hook with the unmodified brief, verified the frozen text and attached the resulting guidance for each assisted run. This tests the hook output, not automatic installation in every host. No human preference is inferred. Results are exploratory.

The originals run offline in separate Edge contexts. The two tabs in each case share storage. The comparison page uses sandboxed apps and a simulated shared store for Link tab. Use Replay for the measured behavior. All running originals fit the page horizontally at 390, 680 and 1280 CSS pixels. That measurement alone cannot rule out overlapping text. The original files are unchanged. Calibrated pointer grips, selectors and earlier failed locator attempts are retained. A completed JSON trace supersedes its earlier locator diagnostic.

See protocol.md, brief.txt, freeze.json, scores.csv, combined.csv and the supplemental summary.csv in study 438. With Playwright, Pillow and Edge, run score.py, send_paths.py and aggregate.py in this directory. The latter checks raw hashes and frozen text. The galleries include 121 replay positions per side, including 16 follow-up positions. steps.py and steps.py Revision check all pairs and both widths against recorded captions and screenshot digests. ballot_test.py uses a disposable database. verify.py checks the recorded verification results and generates verified.json. The separate 2.18.15 candidate has no role in these results.
