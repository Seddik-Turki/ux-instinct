# Selected text after a tab switch

[Blind comparison](http://127.0.0.1:48731/471/Review) · [Blind revision comparison](http://127.0.0.1:48731/471/Revision)

For independent browsing, choose New tab. Full screen A and B keep the current state and hide review controls. Escape returns. For shared practice data use Link tab. Select two characters in the original plan and switch to the linked view. Type a chat draft there. Return and type without clicking the editor, then undo and redo. Replay tests shows the recorded sessions, including the idle second tab condition. Submit saves votes locally.

These are additional measurements of the frozen 462 outputs on one brief. Four builds per condition from GPT-6.3 Astra and GPT-6.2 Sol. No new generations, user ratings or model rankings.

| During the second-tab draft condition | Plain | 2.18.18 | 2.18.21 |
|---|---:|---:|---:|
| Returned focused with range 0–2 and original text | 4 | 4 | 4 |
| Replaced exactly two characters without clicking | 4 | 4 | 4 |
| Undo restored original and redo restored edit | 4 | 3 | 4 |
| Full plan survived closing both tabs | 2 | 4 | 4 |
| Unsent draft survived | 1 | 4 | 4 |
| All checks together | 0 | 3 | 4 |

The same plan failures occurred with the second tab idle. Typing a chat draft caused no additional plan failures here. In one prior build, the history exception occurred in both conditions and the text stayed edited on Undo. Matching the target after Redo alone therefore does not establish working history. This reinforces existing guidance to verify each step and reopen both fields.

## Reproduction

Run trial.py using offline Playwright in Edge, then repeat.py, evidence.py and summary.py. The first pass read textarea selectionStart and selectionEnd. Two contenteditable apps returned null positions. The updated reader uses DOM Range there. Their four original traces are retained. Run 2 supplies the ranges and images for those four paths only. summary.py checks identical text at all nine steps and the same exception list. Fresh runs using the updated harness can read both selection types directly. metrics.csv includes all recordings. scores.json contains one trace per condition and app.

comparison.py builds fresh galleries only. steps.py and steps.py Revision compare desktop and narrow replays with source images. verify.py checks app identity, captures and labels. ballot_test.py uses temporary storage. phone.py 470/Review 470/Revision 471/Review 471/Revision exercises the first pair at 390 CSS pixels. These are desktop Edge viewports, without physical mobile device testing.
