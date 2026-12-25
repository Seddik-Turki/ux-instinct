# Triptych · editing across history boundaries

[Live blind review](http://127.0.0.1:48731/421/Review)

Use Replay tests. The comparison reuses all four unassisted outputs from 414 and four 2.18.7 outputs from 416. No model reruns. Each started in a fresh Edge context. This study tests behavior after users continue typing.

| Outcome | No skill | 2.18.7 |
|---|---:|---:|
| Single inserted edit, Undo twice, Redo, reopen with second draft | 0/4 | 4/4 |
| Individual keystrokes, Undo until empty plus one, Redo up to the same count, reopen with second draft | 3/4 | 4/4 |
| Undo new typing and then undo the two-field restore | 0/4 | 3/4 |
| Both Undo steps then both Redo steps with chat and pose intact | 0/4 | 1/4 |

In all four controls, Redo after a single inserted edit brought two copies of the first message back into the input. Only one sent message was in the thread. Three controls treated separate keystrokes as separate edits and recovered after ten Redo presses. The fourth recreated the earlier text. The assisted apps grouped typing and recovered after one Redo. Never equate the Undo count with recovery success.

One assisted Sol build handled the entire edition sequence. It kept editing state per edition, returned focus to the active version and discarded the sent composer. This observation suggests a mechanism worth testing. It does not isolate the cause.

## Reproduction

Run prepare.py beside 414, 416 and 419. Run probe.py separately for astra and sol with chat boundary arguments. Run typed.py, exhaust.py for astra and sol, then equal.py control. The original exhaust test allowed only as many Redo presses as needed to reach empty. Its trace showed an extra empty Undo could consume another Redo. We retained it and reran the controls with the additional press. The assisted cases recovered before the cap. Run audit.py and inspect results.csv. Each build contributes 27 replay positions. A diagnostic field named typedRoundTrip measures exactly two Undo presses and one Redo. The fullRecovery column allows the additional key presses. All fullscreen and standalone-tab tests passed. The disposable voting test and 432 replay checks at two widths passed.
