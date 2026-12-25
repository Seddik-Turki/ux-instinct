# Sunyard • shared workspace benchmark

[Review](http://127.0.0.1:48731/442/Review) compares plain and 2.18.15. [Revision](http://127.0.0.1:48731/442/Revision) compares 2.18.14 and 2.18.15. Rate the design before using the replay controls. Full screen A or B uses the current live app. Escape returns to the comparison. New tab opens a clean instance. Submit votes saves locally. Link tab shares practice storage.

## Method

One synthetic rooftop planner brief, two runs each on GPT-6.2 Sol and GPT-6.3 Astra, three frozen conditions, automatic activation, no additional design skill, no rerolls. See protocol.md. Findings are exploratory. Replays use native Edge contexts and the original outputs. Preview storage is simulated. No human preference scores are included.

| End-to-end successes out of four | Plain | 2.18.14 | 2.18.15 |
|---|---:|---:|---:|
| Recover draft, click Send, clear it and persist one copy | 1 | 3 | 4 |
| Same via Enter | 1 | 3 | 4 |
| Send from second tab, fresh draft, Undo twice, Redo and reopen | 0 | 3 | 4 |
| Both documents, panel and sent message coexist after reopen | 0 | 3 | 4 |
| Two panels, local Undo, Redo and reopen | 0 | 3 | 4 |
| Tap, hold, Undo twice, Redo on at least one arrow axis | 0 | 3 | 4 |
| Cancel drag with Escape and after changing tabs, including delayed release | 0 | 3 | 4 |
| Complete document version Undo and Redo observed | 0 | 3 | 3 |

One 2.18.14 build could not start. The remaining three passed the primary test. The data cannot distinguish a benefit of 2.18.15 over 2.18.14 from run variability. Two plain builds lost the draft on reopen. A third had duplicate SVG and control IDs and could not open Chat or History. Its available panel tests omitted the preparatory draft, see remaining.py. Unavailable workflows count as zero end-to-end successes. Unmeasured steps remain blank in the CSVs. One 2.18.15 build restored both documents but used a shared editor that hid one document during the Undo cycle, leaving that result inconclusive.

For edits to the same field, a newer value surviving is different from removing just the original edit. No tested build demonstrated selective cross-tab text Undo in this scenario. One candidate chat view was stale on return even though the later draft survived reopen. All seven running assisted builds preserved pending panel Redo in all four paths, including a competing move to the other panel.

Desktop and narrow screenshots are included. One 390 px plain layout had an angle badge covering the location text. No horizontal page overflow was measured. Text geometry checks cannot rule out all clipping or canvas collisions. Preference still needs independent votes.

## Evidence

Run inspect_builds.py, layout_check.py, send_paths.py, score.py, grade441.py and aggregate.py with Playwright and Pillow available. Results are in deliveries/summary.csv, scores.csv, pending/scores.csv and combined.csv. The combined file covers 11 running builds. See failures.json and blocked.json for exceptions. Older .issue files with a corresponding completed JSON record are retained as selector diagnostics. availability.py records a one-time harness adaptation, already applied. No generated app was patched for scoring.

steps.py and steps.py Revision check the gallery and replay contents at 390 and 1280 pixels and live fullscreen state and isolated new tabs at 1280. ballot_test.py uses temporary vote storage. verify.py compares embedded screenshots and captions with evidence and checks gallery coverage.
