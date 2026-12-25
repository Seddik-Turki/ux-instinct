# Folio · keeping both flap edits

[Try the matched pair](http://127.0.0.1:48731/429/Review). Choose Link tab for one side. Drag the left stall in the original and the right stall in the linked tab. Return to the original, Undo and Redo. Repeat on the other side. Replay shows both tabs and a fresh visit. The arrow beside Full screen opens an independent copy.

The prototype uses a single assisted Astra output from research-427, with the same content and artwork on both sides. One side is the original. The other changes only the persistence and history of flap angles. This is a hand-edited demonstration. No model was retrained or retested on new prompts.

The original persisted a project-wide pair of angles. A tab that had never seen the other flap change could reset it in the next save. The prototype stores each flap separately with a revision ID. It applies remote updates and clears stale undo entries for that flap. Each tab keeps its own undo stack during the session. Existing angle snapshots are accepted at load. Unlike the original, undo history does not survive a reload.

| Native browser step | Original angles | Prototype angles |
|---|---|---|
| Start | 76°, 63° | 76°, 63° |
| Second tab after its edit | 76°, 111.1° | 24.2°, 111.1° |
| First tab after Undo | 76°, 63° | 76°, 111.1° |
| After Redo and reopening | 24.2°, 63° | 24.2°, 111.1° |

exercise.py captured the native drags and linked.py repeated the sequence in the live gallery using numeric controls. The linked preview retained 91° and 101° and its local Undo kept 101° on the other flap. verify.py checked 36 replay positions, editor preservation and fullscreen at 390 and 1280 CSS pixels. The review hub's standard fullscreen and fresh tab test also passed.

Scope is independent changes to different flaps. No guarantee for simultaneous writes to the same flap, cross-device synchronization or recovery after storage deletion. Story and notes still use the original whole-document storage and can overwrite each other. See research-428 for the failure across eight builds.
