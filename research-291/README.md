# Marigold · blind festival desk comparison

[Interactive review](http://127.0.0.1:48731/291/Review) · [Brief](brief.txt) · [Frozen protocol](protocol.md) · [Results](summary.csv) · [Usage](usage.csv) · [Follow-up repair](../research-292/README.md)

Rate design first. Try conflicting drafts opens a separate practice copy. In Glass Orchard find Hazel 527 and either send the message or save the announcement. Click Reopen to see which version survived. Reset restores the example. Done discards practice edits. Select A or B and use Left and Right to switch. Submit votes saves ratings on this computer.

Two runs per condition on GPT-6.2 Sol and GPT-6.3 Astra. All eight original apps completed without quality retries. The runner invoked the frozen 2.17.67 prompt hook automatically and appended its 1,365-character response to each assisted request. The synthetic user brief specified no keyboard, conflict or recovery behavior. No design companion. This tests routing and generation. Desktop discovery and production storage are outside this test.

| Passing builds | Unassisted | 2.17.67 |
|---|---:|---:|
| Recover and send the chosen chat draft exactly once | 0/4 | 4/4 |
| Save and reopen the complete chosen announcement | 0/4 | 3/4 |
| Save an announcement in a second tab while keeping chat | 0/4 | 4/4 |
| Send offline, switch films, reload and reconnect with next draft | 2/4 | 4/4 |
| Preserve intentional repeated sends and draft after reconnects | 2/4 | 4/4 |
| Type immediately and select with arrows after Send | 4/4 | 4/4 |
| Complete that interaction through reopening | 2/4 | 4/4 |
| Undo and redo the second tab’s announcement edit | 4/4 | 4/4 |

One Sol build lost the active announcement choice between tabs despite retaining both texts. The two Sol controls lost the next draft on reload. All eight builds passed setup for both conflicting edits. Browser composition simulation produced trusted starts and an untrusted end in calibration. Physical IMEs may differ. Different outcomes in the same build are dependent. Four builds per arm on a single brief give limited evidence. Design preference requires a separate vote.

[Editor checks](fit.csv) cover both fields at 320, 390, 600, 768 and 1280 px. All 80 ArrowLeft then Shift+ArrowLeft checks selected the expected character. The range scan flagged Copper and Sky on one control poster at five widths. A 390 px visual check found the words readable. No other flags or horizontal document overflow. Range bounds cannot certify rendered glyph separation or style quality.

Median uncached input was 6,990.5 tokens unassisted and 14,189 assisted. Median output was 14,644 and 18,449.5. Each assisted generation reported two failed command attempts. The traces do not establish their cause. The usage numbers include the entire generation.

Run scout.py, probe.py, choices.py, workflow.py, focus.py, repeat.py, results.py, costs.py, audit.py, inside.py and fit_report.py with Playwright, Edge and Pillow. Original files run in isolated browser contexts. An early reconnect test relied on a changing queue label. The corrected switch-state test preserves the first attempt separately. Ignore .inside files from the superseded test harness. The final fit scan uses .fit files.

Run compare.py before serving, then preflight.py 390 and 1280 against the local HTML. Hosted locally, verify.py checks 384 recorded states, visual_test.py checks 80 captures, live.py exercises sending, toolbar.py 291/Review checks keyboard scope and ballot_test.py uses a disposable inbox. Sandbox previews simulate storage, including nested editors. One Astra preview uses a message relay for parent access. Reopening practice copies matched the original choices and outcomes at both widths. No user votes were cast during QA.
