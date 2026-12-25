# Pendular · a kinetic sculpture rehearsal desk

[Open the four blind pairs](http://127.0.0.1:48731/382/Review) · [Frozen brief](brief.txt) · [Interaction measurements](audit.csv) · [Counterweight tests](tips/scores.csv) · [Draft tests](summary.csv)

Drag the blue weight past a stop and return it to where you started before releasing. Edit the gallery label, type in chat and undo the label edit. Use Link tab to try a second view of the same app. Full screen keeps the live app. New tab opens a fresh independent copy. Submit saves the vote to the local review service. Replay tests groups the captured stages by behavior.

## Design

Four fresh pairs. Two runs per model on GPT-6.2 Sol and GPT-6.3 Astra. This application had no prior generation trial. The brief specifies the physical geometry and functional scope. It contains no UX checklist. All generations used identical tool and design conditions without an additional design skill. The isolated automatic hook supplied 1,293 characters from frozen 2.17.95 to the assisted runs. All eight outputs started. No model retries or code repairs entered the results. The new routing work in study 383 was conducted separately.

| Test | Control | With skill |
|---|---:|---:|
| Drag by 32° within 5° | 4/4 | 4/4 |
| Orbit, drag, return | 4/4 | 4/4 |
| Return from both stops on every arm | 1/4 | 4/4 |
| Individual counterweight paths | 6/24 | 24/24 |
| Undo and redo after dragging | 0/4 | 4/4 |
| Escape cancels despite late release | 0/4 | 4/4 |
| Resize during drag | 0/4 | 4/4 |
| Arrow key after selecting the arm | 1/4 | 4/4 |
| Repeated arrow presses undo together | 0/4 | 4/4 |
| Independent label and chat Undo | 0/4 | 4/4 |
| Recover the last unsaved label edit after immediate close | 1/4 | 4/4 |
| Recover the last chat edit after immediate close | 0/4 | 4/4 |
| Fresh message via button and Enter | 4/4 | 4/4 |
| Restore unchanged draft and send via either path | 0/4 | 4/4 |
| Edit restored draft, send and reopen cleanly | 0/4 | 4/4 |
| Send unchanged draft from second tab | 0/4 | 4/4 |
| Two initially empty tabs retain independent messages across send and reopen | 0/4 | 3/4 |

Each counterweight was pulled 12° beyond each physical limit. A pass requires reaching the limit, no jump on grab, returning within one degree and keeping both neighbors still. Tests use browser pointer events and the app's displayed angles. Paths within one generation are correlated. The independent blue shaft test also covered a normal return and a 24° overshoot. Ordinary returns passed in all builds. The controls that drifted returned 12° to 13° off target in the counterweight tests. All 24 assisted returns were exact at the precision displayed.

Controls lost unsent text on reload, so the restored Send tests stopped before delivery. Three controls offered explicit label saving. The abrupt close test measures unsaved recovery. All three manual Save buttons retained the exact label across close and reopen in explicit_save.py. Arrow results apply after directly selecting an arm. A range input may offer separate keyboard access.

In the shared draft conflict test, the first tab replaced an existing message after the second opened it. Only one assisted app let the second send the older version and retained the newer edit. Two synchronized the newer text before Send, so the test stopped. The other warned of a newer draft and declined the stale send. These are different conflict policies. See study 384 for the separate two-empty-tab test.

Mean output was 14,712 tokens without the skill and 20,850 with it, a 42% increase. Input means were 18,278 and 18,550. Initial layout checks at five widths detected no text collisions. These checks do not establish visual preference or guarantee every screen fits. One task and four runs per condition are too few for general claims.

## Verification

Native pages ran offline with browser storage. The interactive gallery uses isolated simulated storage. The first automatic oblique probe for the second Sol control missed the visible blue weight. The original trace remains under objectpick in outputs. Retesting at the visible weight center passed. Two builds used simultaneous perspective and front views. Their selectors target the existing front scene. The inspection harness accepted a local WebGL uniform lookup named location and empty sandboxed field frames. Original model outputs remained byte-identical.

Run audit.py --live, report.py, limits_report.py, tip_report.py and siblings_view.py using Playwright and Pillow. steps_test.py verified 80 stages for both sides in all four pairs at 390 and 1280 pixels. live_tab.py verified independent tab dimensions and chat entry. linked_live.py compared peer behavior to native pages. All eight live apps entered and exited fullscreen with their instance intact. Ballot checks used a temporary database. The gallery embeds screenshots and is approximately 84 MB.
