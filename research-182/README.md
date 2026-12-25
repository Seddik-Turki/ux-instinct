# Waxwing · Composing text across interruptions

[Open blind comparison](http://127.0.0.1:48731/182/Review)

Reused the eight original apps in 173. Two runs each on Astra 6.3 and Sol 6.2. Each case uses a separate offline Edge context. Seed an edit, start Japanese composition, confirm or cancel, use Save where explicitly offered for notes, close and reopen. Check the expected suffix ignoring terminal whitespace. A pass requires recovery without finding the unfinished string in localStorage during either sample. These are repeated observations on four apps per arm.

| Field | Action | Version | Unfinished stored | Still stored after | Restored | Both checks pass |
|---|---|---|---:|---:|---:|---:|
| chat | confirm | Without | 2/4 | 0/4 | 2/4 | 0/4 |
| chat | confirm | 2.17.34 | 0/4 | 0/4 | 4/4 | 4/4 |
| chat | cancel | Without | 2/4 | 0/4 | 2/4 | 0/4 |
| chat | cancel | 2.17.34 | 0/4 | 0/4 | 4/4 | 4/4 |
| notes | confirm | Without | 2/4 | 0/4 | 4/4 | 2/4 |
| notes | confirm | 2.17.34 | 0/4 | 0/4 | 4/4 | 4/4 |
| notes | cancel | Without | 2/4 | 0/4 | 4/4 | 2/4 |
| notes | cancel | 2.17.34 | 0/4 | 0/4 | 4/4 | 4/4 |

The CDP simulation generated trusted compositionstart and composing input events. Edge marked compositionend untrusted. Initial probes in the root stopped at that flag. measure.py records it and verifies the field value and end event instead. The two storage samples can miss short writes and encoded text. This test covers localStorage only and cannot establish what a physical keyboard would do. A saved value is local to the app and does not imply network transmission.

All 16 live panels accepted typing without page overflow. Twelve recovered the ordinary draft. The 256 replay rows matched at both widths. Disposable Submit checks passed, including failure and retry.

For reproduction use the adjacent 173 original apps and adapters, run measure.py separately for control and nudge, then compare.py and report.py. Open the recorded steps on the local hub. Live previews simulate storage and can differ from original apps.
