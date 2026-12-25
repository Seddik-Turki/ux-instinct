# Folio · unseen application

[Blind comparison](http://127.0.0.1:48731/392/Review) · [Audit](audit.csv) · [Protocol](protocol.md) · [Method](methods.md) · [Two commissions](books.csv)

The frozen 2.17.99 hook selected a 538-character generic prompt for this previously unseen book-conservation workbench. It missed cover manipulation and direct editing checks. No model reviewed source code or ran commands. Each group had two Astra 6.3 and two Sol 6.2 generations. One build in each group failed on startup. A third build had a working viewer and an inaccessible conversation. All failures stay visible. No rerolls.

* Six apps responded to dragging and immediately undoing a report edit. No app cancelled a cover drag through release or undid a committed movement. The five with working conversations all failed to undo the report edit independently after typing in chat. Separate taps and a held key did not produce usable history in those apps.
* Switching between commissions retained each draft in all five accessible workflows. Four recovered both drafts after closing the tab. All five retained deliberately saved report edits and separated the sent messages, with missing drafts retyped before sending. An unsaved report was lost in one app with explicit Save. See report.csv and books.csv for per-build details.
* A 390 px layout flag on Winter Almanac was a horizontally scrollable picker. mobile.py moved it fully into view and selected it. See mobile-winter.jpg. No visual-preference inference from functional checks.

## Excluded diagnostics

The failed Sol control used a reserved GLSL word. Renaming that variable restored the model, chat content and a 40° to 41° change. The failed Astra assisted build declared bottom twice. Renaming the board geometry local restored startup, report text and angle adjustment. A second Astra assisted build reused six SVG IDs. Pressing the arrow on the range changed its own value to 41 while the angle display stayed at 40. Renaming only those SVG IDs and their use references restored chat, Send and Enter, and both readings reached 41. See shader.py, isolate.py, sendcheck.py and diagnostic/*.json. None of these changes enter the measured apps.

QA. Verified 58 replay frames on eight sides at 390 and 1280 CSS px (928 image and caption checks), fullscreen and independent tabs on each, and an isolated ballot test covering partial submission, edits, persistence, errors and retry. The ballot and replay harnesses allow only the recorded app errors in failures.json. Both known startup failures and the unavailable conversation were reproduced in the independent tabs. The original failed scripts remain in their respective frames. Fullscreen preserves the live state, whereas New tab starts fresh.
