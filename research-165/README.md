# Undo lab

[Run three controlled comparisons](http://127.0.0.1:48731/165/Review). These are hand-built, visually matched demonstrations. Try the tasks before revealing the sides. The Send button only echoes text locally. Submit uses the local review server.

In Edge, native.py edits a label, sends Violet, types Ochre, undoes twice and redoes once in chat, then undoes and redoes in the label. Each row combines single-insertion and individual-key text entry with keyboard and browser history commands.

| Fields in separate frames | Clear value | Replace sent input |
|---|---:|---:|
| Neither | 0/4 | 0/4 |
| Chat only | 0/4 | 4/4 |
| Chat and label | 0/4 | 4/4 |

With both fields in the same document, clearing the sent field brought back VioletViolet on Redo. Replacing the textarea stopped that symptom but exposed the other field's history after the chat draft was exhausted.

In third.py we added a title outside the frames. After editing all three fields we undid the label twice. With only the chat isolated, the title changed too in 4/4 checks. With both editors isolated the title stayed intact and the complete sequence passed 4/4. This supports keeping the existing guidance for multiple editable fields. No cross-browser inference or production-editor requirement follows from this small test.

The styled demo is separate from the 32 native control trials. Both sides of three pairs were exercised at 390 and 1280 px. All 12 outcomes matched predictions. Disposable ballots passed partial save, update, retry and reset checks. Run native.py, third.py, demo.py, demo_test.py and ballot_test.py in this folder. The last three scripts depend on the adjacent gallery and local server.
