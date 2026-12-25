# Relay · newsroom

[Blind pairs](http://127.0.0.1:48731/398/Review). Submit saves locally. Full screen preserves the live app. The arrow opens a separate copy. Link tab shares one side's practice data. Replay shows recorded tests. Vote before reading further.

## Scope and observations

See protocol.md, brief.txt, freeze.json, audit.csv, isolation.json and usage.csv. Two runs per arm per model on Sol 6.2 and Astra 6.3. The frozen 2.18.2 hook automatically selected the 1253-character guidance. No separate design skill or tool calls. No rerolls.

All eight started, accepted changes to three fields, passed immediate Undo/Redo in the introduction, kept both edited stories and delivered messages once after reload. One control lost both unsent drafts on close. Missing text was retyped before testing Send. Three controls and four assisted builds shared the draft with another tab. Four assisted builds and zero controls reflected remote delivery with a cleared draft on the original tab. These are different tests.

No build correctly undid the introduction after typing in all three fields and clicking back in the introduction. All four controls instead undid chat. Three assisted builds did nothing and one undid the script. Restoring the original three values after Redo alone does not establish a correct Undo. See metrics.py. A separate Edge fixture tested three history arrangements and motivated the targeted 399 change. That fixture is excluded from app counts.

Mean reported tokens for control and assisted were 18,201 vs 18,454.5 input and 12,268 vs 16,584.5 output. Visual preference is unmeasured.

## Browser checks

Native tests used separate offline Edge contexts. The temporary preview harness initially used an insecure blank page and lacked allow-forms. This caused preview-only failures. The real hub uses a secure local context and permits sandboxed forms. All eight independent tabs were checked for isolated context, size and actual Send. Fullscreen transitions preserved state and original dimensions on all eight. Ballot save, update, retry and persistence passed using a disposable database.

The strict replay test flagged an exception while removing the second Astra assisted preview. Its pagehide listener calls tell on an already detached child frame (lines 663 and 1251). This is a genuine app issue. See teardown.jsonl. replay.py records this precise stack separately when switching to pair four and verifies every image and caption. 21 steps × 8 apps × 2 widths passed (336). Unchanged generated apps. The failed selector probes in checks/*.issue came from looking for the second Sol chat log outside its frame. The corrected tests read the log inside the frame.
