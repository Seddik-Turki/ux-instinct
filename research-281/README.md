# Tideline · recovery and keyboard study

[First blind round](http://127.0.0.1:48731/278/Review) · [Routing follow-up](http://127.0.0.1:48731/280/Review) · [Per-build results](paired.csv)

One synthetic app brief, GPT-6.2 Sol and GPT-6.3 Astra, two runs per model and condition. The four controls appear in both galleries. There are twelve distinct generated apps. Treat the later round as a development test. Both skills ran through the prompt hook automatically. We supplied no keyboard, recovery or visual style requirements to the plain app request. We used no extra design skill.

| Passing builds out of four | Control | 2.17.64 | 2.17.65 |
|---|---:|---:|---:|
| Offline send, switch, reload and reconnect | 3 | 4 | 4 |
| Second tab saves a briefing without erasing chat | 0 | 4 | 4 |
| Two intentional identical sends survive two reconnects with next draft | 3 | 4 | 4 |
| Type 100 ms after clicking Send and select with arrows | 4 | 2 | 4 |
| Same sequence with close and reopen | 3 | 2 | 4 |
| Arrows and selection in chat and notes | 4 | 4 | 4 |
| Undo and redo the briefing edit | 4 | 4 | 4 |

Each control lost both the sent copy and next draft after the second tab saved. The older assisted Sol runs passed once we explicitly clicked the composer again. Both dropped typing in the supplementary no-click test. The revised runs passed. Neither the inline cue nor the revised editor structure can be isolated as the cause in this sample.

The first two rows follow the frozen protocol. The rest are supplementary diagnostics. Signal 419 counts transcript copies, not real network delivery. Pending status is a keyword heuristic and is excluded from the score. The arrow probe checks caret positions and focus with a two-line test string. A setup timeout on one field was archived before rerunning. A hidden input and stale display selectors also required adapter corrections. No generated app was changed to improve its recorded score.

At 320, 390, 600, 768 and 1280 px the visible main-page text scan found no overlapping boxes or horizontal page overflow. The SVG scan additionally checks labels inside each diagram. One possible clipping flag at 600 px was readable on inspection. These scans omit canvas lettering, hidden panels and nested editor contents. Judge design independently. The median output token counts were 16,557, 17,140.5 and 23,749. No cost or general design improvement is inferred.

Run audit.py after each gallery has all original data. It checks the freeze files, prompt IDs, bytes, unique builds, setup and trial hashes. The added probes are run.py, focus.py, arrows.py and labels.py with argument 278 or 280. All are local, offline browser tests. The later set skips repeated controls.
