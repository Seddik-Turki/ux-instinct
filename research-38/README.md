# UX Instinct · Round 38

Open Review.html directly in Edge. Choose a pair, vote on design, then expand the task and try both sides before revealing the labels. Use separate votes for design and interaction. Export CSV before moving the file or switching browsers. Saved votes belong to that browser and file. Reopen carries over the side's simulated local storage only. Restart and switching trials reset the apps. Use synthetic data.

Open Results.html after voting. Keep the pilot directory beside it. Use the slider, compare either revision with the original and inspect the extra checks separately. The screenshot measurement counts pixels whose largest channel changed by more than 16. Movement of a few pixels can change many edges. This measures similarity and cannot predict preference.

## Method

The frozen 2.12.2 package supplied checks through its automatic router, after a shared design draft. It was never injected into the initial brief. Both sides received identical general revision instructions. This tests the routing harness. It does not measure whether a host IDE discovers the skill independently. The three synthetic apps each used one design direction and one draft. Two models made two paired attempts per application. Repeats share the same starting point. Treat these as case studies. No user votes are included.

Read protocol.md, outcomes.csv and supplemental.csv. Require success at both widths for each primary check. Missing or unclear observations stay separate. The aggregate counts give more weight to the viewer, which has five tasks. A session-only draft is a miss for fresh-tab recovery even when it survives same-tab reload. The modified Enter events use a physical keyboard at narrow browser width. IME is a synthetic composition event. Device testing is still needed.

The gallery isolates each app in a sandboxed frame with in-memory stores and simulated locks. Dialogs and some browser capabilities are unavailable. The local action tests use isolated offline Edge contexts, a synthetic origin and real browser storage. They can exercise two tabs, native fullscreen and interrupted saves. The second Astra control for Prism used a different heading and visibility button label. The test locators were expanded for those equivalent controls and the case was rerun on the unchanged output.

## Offline verification

From this folder use Python with Pillow and Playwright, plus a local Edge installation. Run python review.py followed by python report.py and python summary.py. Then run verify.py, reopen.py and report_check.py with Python. pack.py repeats verification in a clean extraction. The skill archive and its unpacked files are included for audit. No installation is needed for the gallery. The model runner pilot.py is unnecessary for verification and can make hosted requests if invoked. Avoid opening raw generated HTML outside the sandbox.

The original briefs, output digests, metadata and router are included. Audit checks cover inputs and outputs. Raw model response wrappers are excluded. Changes proposed after this freeze are evaluated separately.

## Findings after voting

| Primary checks passing at both widths | General revision | With 2.12.2 |
| --- | ---: | ---: |
| Beacon | 4/8 | 6/8 |
| Margin | 8/12 | 12/12 |
| Prism | 16/20 | 20/20 |
| Total | 28/40 | 38/40 |

The 10 additional passes were four immediate undo and redo cases, four native fullscreen shortcuts and two offline delivery plus draft recoveries. The two remaining misses were Astra revisions that recovered the queue and same-tab draft but did not show the unsent Studio draft in a fresh tab. The matched controls failed the same task through lost queued messages.

All four guided messaging revisions changed plain Enter to send at 390 pixels. All four controls preserved the original newline. A separate two-tab experiment in Round 39 also found that reviewers can lose a competing edit. These failures justify a targeted replay before adopting this version.

Guided screens were closer to the original in 23 of 24 width comparisons. Median changed pixels were 2.81% with guidance and 11.67% with a general revision. No design preference has been inferred. Across twelve revisions per side, reported input tokens averaged 23,328 versus 23,060 and generated tokens averaged 5,217 versus 4,728. These totals include the harness and shared HTML. Cache reuse varied.
