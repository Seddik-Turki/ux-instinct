# UX Instinct · Round 30

Open Review.html for the single-tab ballot and Two-tabs.html for the separate Relay interruption ballot. Use Edge or Chrome, fictional text and a full-width window. Each ballot randomizes its own sides, so A may change between files. Vote on design first, open the task, then vote on interaction. CSV contains the answer key. Ballot storage depends on the browser's local file settings. Switching apps resets the embedded apps.

## Read after voting

Two targeted replays on known misses. The same Astra drafts, application briefs, design direction and Sol reviser were used in both rounds. One generated revision per version per app. The earlier arm is 2.10.6 from Round 29. The new arm is frozen 2.11. Both use automatic topic selection in the harness. This measures the selected guidance, without testing whether an installed agent independently loads the skill. No new unassisted control. Phone and desktop checks exercise the same outputs.

| Task | 2.10.6 | 2.11 |
| --- | --- | --- |
| Queue in Timing, edit a Launch draft from an older tab, reopen and reconnect | Send lost, draft survives | One copy in Timing, draft survives |
| Reconnect repeatedly and send identical text twice intentionally | Pass | Pass |
| Accept a suggestion and immediately press Ctrl+Z | Fails | Fails, focus falls to the page |
| Use visible undo and redo buttons | Pass | Unavailable |
| Add duplicate text before the target, accept, type, undo twice | Second undo misses review | Both undos and both redos in order |
| Overlapping saves to separate articles | Both survive | Both survive |

2.11 selected outbox automatically on Relay, adding it to chat and outcome. Folio selected reviewedits, edits and editor. The generated review file lost the buttons present in the prior revision. The design draft itself had no such buttons. The next test should require immediate keyboard recovery from a disappearing accept button and a usable touch path.

Both widths (390 and 1280 CSS pixels) gave the same outcomes in offline Edge. The messaging test distinguishes completed outbox history from pending sends by checking its status label. Two-tabs.html simulates shared memory for sequential actions with per-frame locks. The independent relay_extra.py browser test uses actual same-origin tabs and native storage. No live delivery backend was used. A native Ctrl+Z test on Windows cannot establish macOS or mobile keyboard behavior.

Initial screenshot drift from each draft, counting pixels with any RGB channel change above 16, stayed at 0% for Relay. Folio changed from 9.266% to 8.916% at 390 and 2.376% to 0.011% at 1280. Duplicate captures of each input draft matched. Pixel similarity measures preservation only. No human preference is inferred.

## Recheck locally

The two HTML ballots stand alone. For development, unpack UX-Instinct-v2.11.zip into research-30/release with package directly under release. From research-30 use Python 3.12, Playwright with Edge and Pillow. Run python audit.py to reconstruct the two current prompts and verify their hashes. Run python review.py and python tabs.py to rebuild. Run python validate.py and python verify_tabs.py to check ballots. Use python -X utf8 followed by each script and the argument skill for relay.py, relay_extra.py, folio.py, folio_overlap.py and history.py. Use python drift.py to compare bundled captures. The archive includes just the matching earlier outputs. Keep both sibling directories together. No inference is needed for these checks. The separate pilot.py generator invokes hosted Codex if run directly on a missing trial.

2.11 SHA-256 is 9240b92afca086e6b8c9211a09258860fa47e81d459d468870fde0e647e57ef4. Candidate only. No local install or public release.
