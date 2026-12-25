# A late save after Send

The first assisted Astra app in [Playbill Lane](http://127.0.0.1:48731/206/Review) had Signal 419 in its composer immediately after a successful Send, before any Undo. Its offline next draft read Signal 419Next paragraph across three fresh runs and a delayed run. Only one message was queued.

The outgoing input's blur listener could persist stale text as the input was replaced. In a separate diagnostic copy, blur.py marks the new input current before removing the old one and skips blur saves when the event target is no longer current. Original outputs and benchmark scores remain intact.

| Edge check | Original | Diagnostic copy |
|---|---:|---:|
| Immediate offline typing and recovery | 0/2 | 2/2 |
| Send then Undo and Redo by shortcut | 0/2 | 2/2 |
| Same via browser commands | 0/2 | 2/2 |
| Offline switch, restart and reconnect | 0/2 | 2/2 |

These are repeated checks of one implementation. The change combines two related lines of defense. It does not measure whether a future model will apply the rule. Run blur.py from this directory with the original study 206 present. Existing observations are preserved.
