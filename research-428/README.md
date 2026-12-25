# Folio · two-tab interruption study

[Four blind pairs](http://127.0.0.1:48731/428/Review) · [Matched flap prototype](http://127.0.0.1:48731/429/Review)

Use Link tab A or B to open a second live view of one side. New tab starts independently. Full screen preserves the current preview. Replay tests shows native browser captures. Submit records preferences locally.

The eight unmodified Folio builds from research-427 ran again in Edge. Two tabs shared storage inside one isolated offline browser context per test. Every acting tab was foregrounded. Tabs 1 and 2 were closed before tab 3 was opened. New synthetic edits were made with ordinary controls. This isolates stale copies without requiring simultaneous input or a network. Preview storage is simulated. Results use the original files.

| End-to-end result | No skill | 2.18.12 |
|---|---:|---:|
| Both writing edits reopen together | 0/4 | 0/4 |
| Mixed sequence keeps left flap | 2/4 | 4/4 |
| Mixed sequence keeps sent message | 2/4 | 4/4 |
| Other tab loads the existing draft | 3/4 | 4/4 |
| Original tab clears it after remote Send and sees one message | 0/4 | 4/4 |
| New draft survives Undo twice, Redo once and reopening | 0/4 | 3/4 |
| First tab sees both flap edits before Undo | 0/4 | 0/4 |
| Both flap edits survive Undo, Redo and reopening | 0/4 | 0/4 |

In every assisted mixed run, the later edit to notes survived and the earlier story edit was absent from the active edition. In a follow-up, one build restored it through Other tab draft, replacing the newer notes. See [the writing study](../research-430/README.md). Two controls retained only the notes. Two retained only the story. In the chat test, three controls resurfaced previously sent text while the fourth failed to load the shared draft. In that fourth build dependent captures are marked unavailable. One assisted build kept sent text out of the composer but failed to recover the new draft with one Redo.

The three test groups are independent. A lack of live synchronization alone would not establish data loss. The reopened state and exact angle or text comparisons establish what remained visible. No claim is made about recovering buried versions from internal storage. The original brief did not request collaboration. This is an exploratory test of what happens when one person opens two tabs.

The initial mixed captures under trials checked a hidden thread. Some apps lazily render messages. Use mixed for the corrected complete run with Chat opened explicitly. Run check.py, mixed.py, assess.py then review428.py in a fresh copy with adjacent 427. summary.csv contains the measured outcomes. In the working gallery 400 replay positions were checked at two widths, including unavailable steps. Standalone tabs, fullscreen, editing across the transition and temporary-database ballot tests passed. Review results are separate from human votes.

