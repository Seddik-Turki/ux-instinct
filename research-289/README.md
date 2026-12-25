# Overlapping edits to one field

[Try conflicting drafts](http://127.0.0.1:48731/289/Review) · [Original results](conflicts.csv) · [Follow-up repair](../research-290/README.md)

Compare 2.17.64 and 2.17.65 on the same earlier Tideline builds. Open Try conflicting drafts. Select Chat or Briefing. In Salt Marsh, try to recover Hazel 527. Switching A and B preserves practice edits. Reset restores the current side and scenario. Done drops the practice copies. The main apps and votes stay separate.

## Test

Start a composition in tab A. Before it finishes, enter Hazel 527 in tab B on the same field, saving the briefing when applicable. Confirm Birch 416 in tab A and save if applicable. Close both tabs. Reopen and inspect the field and localStorage. Repeat in a fresh context for the later builds, choose Hazel 527 through the offered UI, send or save, then reopen. For chat check for exactly one Hazel 527 message and no Birch 416 message. For the briefing check the entire active value against the expected edited text.

| Both markers found in storage | Control | 2.17.64 | 2.17.65 |
|---|---:|---:|---:|
| Chat | 0/4 | 0/4 | 4/4 |
| Briefing | 0/4 | 3/4 | 4/4 |

The direct choice test covered only 2.17.65. All four chat apps sent the requested alternative. Three briefing editors restored it. One retained both markers but offered no choice after Save. The earlier storage results cannot establish recoverability. These trials probe the same twelve synthetic builds. Composition uses Chromium browser protocol input as calibrated in 286. The browser reports an untrusted compositionend. Physical input methods, simultaneous server writes and actual network delivery are untested.

## Reproduction

Run probe.py for 278 and 280, choose.py 280 and seed.py for each group, then report.py and compare.py. The replay states are recorded localStorage entries of these synthetic apps. The original sample data and the two test drafts are included. Live sandbox adapters isolate storage. The recorded observations use originals. An initial selector for one Sol build clicked the preceding version button. Its attempts remain in selector-initial. The corrected selector targets the button following the relevant preview.

Run verify.py with 390 and 1280, then ballot_test.py. The lab exercised 32 side and field combinations including the original missing-choice behavior. The tests use a disposable voting inbox.
