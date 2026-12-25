# Replacing a selected word after a chat interruption

[Review eight pairs](http://127.0.0.1:48731/251/Review) · [Protocol](protocol.md) · [Results](results.csv)

Sixteen original Floret and Nightjar builds each ran once with an idle tab and once with an unsent chat draft in that tab. Every run preserved the selected word and focus and replaced the word correctly, including Undo and Redo. Only the last step exposed data loss.

| Reopened state | Without | With |
|---|---:|---:|
| Edit retained with idle tab | 6/8 | 8/8 |
| Edit retained with chat draft | 6/8 | 8/8 |
| Draft retained after document edit | 2/8 | 8/8 |
| Both retained | 0/8 | 8/8 |

In the two Nightjar controls that lost the edit, probe.py confirmed the new document marker in local storage before closing the writer and again after closing it. After the second tab closed and the app reopened, the marker was gone. Both apps save their whole state on pagehide. This happened even when the second tab was idle. In the chat condition the chat marker was absent before and after closing the writer and returned on reopening. The probe records boolean marker presence only. This diagnoses these two builds, without claiming a universal cause for the others.

Run run.py 234 show and run.py 244 show, then probe.py 244, inspect_runs.py and compare.py. The gallery uses the same adapted preview sources as study 249. The last replay step compares the complete reopened text and the private draft. check_sequence.py verified 384 table rows and replay keyboard controls on phone and desktop widths. ballot_test.py exercised Submit on a disposable server. No visual judgment is inferred.
