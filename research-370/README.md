# Foldline follow-up

[Try the blind pairs](http://127.0.0.1:48731/370/Review) · [Compare skill versions](http://127.0.0.1:48731/371/Review) · [Working Astra pair](http://127.0.0.1:48731/373/Review) · [Draft repair](http://127.0.0.1:48731/374/Review) · [Measurements](audit.csv)

Four new automatically assisted builds using 2.17.93 against the four unchanged controls from study 365. Two runs each of GPT-6.2 Sol and GPT-6.3 Astra per condition. The brief was reused to test a known issue. This is a development comparison. Generation cost averaged 20,123 output tokens with the cue and 16,642 without. No visual preference is inferred from layout checks.

| Outcome | No skill | 2.17.93 |
|---|---:|---:|
| Started | 3/4 | 3/4 |
| Independent note and chat undo/redo | 0/3 | 3/3 |
| Recovered notes after abrupt close | 3/3 | 3/3 |
| Recovered chat after abrupt close | 0/3 | 3/3 |
| Grouped arrow adjustments | 0/3 | 3/3 |
| Orbit and return | 2/3 | 3/3 |
| Plan available | 2/3 | 3/3 |
| Plan drag undo/redo | 0/2 | 3/3 |
| Plan cancel | 0/2 | 3/3 |
| Both stop returns exact | 1/2 | 3/3 |

Rows after startup use operable apps. Plan gestures require a working plan. Two assisted apps completed sending after reload. The third rejected an unchanged draft. The controls lost their drafts and the harness typed them again, so their successful posts are not equivalent. Both primary Send paths worked on fresh text in all three running assisted apps.

The second Sol control and second assisted Astra had startup errors. The second Astra control had duplicate SVG IDs. No repair contributed to scores. Original Astra pointer probe failures are in pre-stage. Its canvases delegate events to their stage, so the hit test now accepts that element directly. No app code was changed.

Run audit.py --live and limits_report.py with Playwright and Pillow. 528 replay checks passed. Tested independent tabs, real fullscreen, desktop and phone controls and voting against temporary storage.
