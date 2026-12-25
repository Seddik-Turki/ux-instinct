# Lantern · blind transfer

[Try four live pairs](http://127.0.0.1:48731/419/Review). Choose Full screen on either side to keep its live state or New tab for a fresh copy. Use Submit to record a ballot on this computer. Vote on the design before reading below for an independent first impression.

## Design and behavior

Two generations per model per condition on a single new brief. GPT-6.3 Astra and GPT-6.2 Sol were given a 3D museum planner with glass screens, writing history and team chat. The assisted runs received 1,291 characters selected by the automatic 2.18.9 inline hook. The phrase “saves and restores” missed the supplemental writing-history check. The general rotation and chat checks activated. The outputs were frozen, without repairs, rerolls or an additional design skill.

| Observed outcome | No skill | 2.18.9 |
|---|---:|---:|
| Both glass screens could be dragged separately | 4/4 | 4/4 |
| Click, nudge with Right, hold Right, then Undo in two steps | 0/4 | 4/4 |
| Undo and Redo after both direct drags | 0/4 | 4/4 |
| Escape and switching tabs cancelled through release and reload | 0/4 | 4/4 |
| Undo affected only the focused writing field | 0/4 | 4/4 |
| Local Send, close offline, reopen, retain and send second draft | 2/4 | 4/4 |
| One restore returned both texts and survived reopening | 3/4 | 2/4 |
| Undo restore from either writing field | 0/4 | 0/4 |
| Undo new typing after restore | 4/4 | 4/4 |
| Second Undo recovered both prior texts | 0/4 | 0/4 |

One control shared the ID chat between an SVG symbol and the chat panel. The Chat tab opened a blank pane. Its unavailable message checks count as incomplete in the all-build comparison. The remaining controls split into two successes and one draft loss. The blank panel remains visible in replay. For this build we exercised 3D and writing independently. No synthetic messages were inserted into the hidden field.

Three builds provided independent histories per field. Separate saves and restores recovered both fields in all three. The control and one assisted build kept them on reopening. A second assisted build lost the restoration on reopening. Independent histories are a valid interpretation of the brief. They do not satisfy the stricter one-action recovery criterion.

All eight initial layouts showed no page-level horizontal overflow at the measured widths. Inspect the stage at different sizes for clipping and occlusion, especially where the two screens overlap. The gesture tests use visible points and measure both angles. Opening chat changed stage height for two builds, so the initial grip or orbit paths were retained under calibration and repeated against the visible geometry. These are interaction results, not votes on aesthetics or a proof of physical projection accuracy.

## Evidence

See protocol.md, freeze.json, audit.csv, extra.csv and boundary.csv. Each build has 73 replay positions. The separate per-field follow-up is in checks/*.separate.json. Read the chained bothUndo and fullRedo fields for the restoration sequence. A single value matching a target after a failed Undo does not prove Redo. The original tests used local state in Edge. Going offline and reconnecting did not exercise a real message server.

The local comparison preserves sandboxing and uses practice storage. Only three empty, sandboxed editor frames were allowed through the preview checker for an app with static frame markup. Run audit.py, extra_audit.py and boundary.py with offline Playwright and Pillow to verify the records. The interactive gallery is frozen to preserve ballots.

## Gallery verification

All eight fullscreen cycles and eight new-tab openings passed. Seven new tabs accepted a message. For the build with unreachable chat the check verified the missing composer and edited the wall label. Live fullscreen preserved draft changes and angles across all eight tests, using guide text in that same exception. The first multiline check used End, which placed the caret at the end of the current line. The marker persisted there. The repeated check used Ctrl+End for document end. See calibration/end-line. All 1,168 replay positions at 390 and 1280 px passed, with no replay script errors. The disposable ballot check covered partial saving, amendments, persistence and retry.
