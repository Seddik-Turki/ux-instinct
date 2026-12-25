# Folio · follow-up

[Open the four blind pairs](http://127.0.0.1:48731/394/Review) or [revisit the first round](http://127.0.0.1:48731/392/Review). Vote before reading results. Full screen A/B keeps the running app. The arrow beside it starts a separate copy in a new tab. Submit saves locally in the review hub.

## What changed

The first Folio run exposed a routing miss on an illustrated book with a movable cover. The experimental v2.18.0 candidate selects the existing angular interaction cue automatically. It is frozen in research-393 and has not been installed globally. We ran two new samples each on GPT-6.3 Astra and GPT-6.2 Sol. The same four unmodified controls from study 392 remain in place, including the one with a shader startup error. This is a targeted retest on a known prompt. It cannot establish generalization or separate model sampling variance from cue effects. The candidate also activated on four of ten held-out negatives in study 393.

## Browser observations

| Check | Controls | Revised |
|---|---:|---:|
| Started | 3/4 | 4/4 |
| Immediate report undo | 3/3 | 4/4 |
| Report undo after switching fields | 0/3 | 4/4 |
| Held arrow, two taps and empty history (each) | 0/3 | 4/4 |
| Drag moves and commits | 3/3 | 4/4 |
| Escape survives late movement, release and reload | 0/3 | 4/4 |
| Undo and redo committed drag | 0/3 | 4/4 |
| Both reports survive | 3/3 | 4/4 |
| Both drafts survive tab close | 2/3 | 4/4 |
| Separate sends and clean drafts after send | 3/3 | 4/4 |

After startup, denominators count runnable apps. Missing drafts were retyped for separate Send checks. The original assisted round also had three runnable builds and none passed the drag cancellation or pose history tests. No visual preference is inferred. Width checks flagged intentionally offscreen accessible labels and a horizontally scrollable control. No comprehensive text overlap or camera geometry guarantee follows.

Mean reported input/output tokens per build were 18,247 / 20,148 for controls, 18,361 / 19,420.5 for original assistance and 18,526.5 / 22,392.25 for revised assistance. Revised output averaged 11.1% more than controls. See usage.csv.

See protocol.md, methods.md, audit.csv and failures.json. Browser tests used separate offline contexts. The interactive preview uses isolated storage. Replay captures the native tests. The external preflight checks are documented in research-395.


Live gallery QA passed all eight fullscreen transitions and eight independent tabs, including reproduction of the known startup failure. Replay passed 58 steps on each side at two widths (928 checks). Partial votes, updates, persistence, flags, failure and retry passed in a disposable database.
