# Folio · blind transfer study

[Try four interactive pairs](http://127.0.0.1:48731/408/Review). Choose the design first, then test editing. Full screen preserves changes. New tab starts clean. Replay tests includes the online and interrupted messaging sequences. Submit saves locally. Vote before reading on.

## Method

Fresh synthetic catalogue workspace. Two runs each with GPT-6.3 Astra and GPT-6.2 Sol per condition. Eight unique builds. No tool use, repairs, rerolls or extra design skill. Frozen 2.18.4 inline hook chose the version history and messaging guidance in each assisted run. The brief specifies product features without UX instructions. See protocol.md, brief.txt, freeze.json and revised.txt. Reconnect, two-message typing and visible button trials were added during analysis and are exploratory.

| Browser result | Control | Assisted |
|---|---:|---:|
| Undo only the label after editing all three fields, then Redo | 0/4 | 4/4 |
| Both entries retain both prose fields after closing | 4/4 | 4/4 |
| Both unsent drafts recovered | 2/4 | 4/4 |
| Restore old edition, reopen and recover newer prose from history | 4/4 | 4/4 |
| One copy in thread and clean newer draft after reopening restored edition | 2/4 | 3/4 |
| Ctrl+Z from label reverses entire edition restoration | 0/4 | 2/4 |
| Two messages typed online, clean composer and one of each on reopen | 4/4 | 4/4 |
| Same with first message queued offline | 4/4 | 3/4 |

Both assisted Sol editors reversed only the label via keyboard. All four assisted apps had a visible matching Undo action that brought back both prose fields. A matching visible action appeared in one control and changed chat instead. This search used the accessible names Undo and Undo restore and may include an ordinary editor button.

One assisted Sol build kept queued text in the composer until delivery. Replaying the same keystrokes after Send appended Slate 77 to Brick 42. Reopening after reconnect and a second Send showed Brick 42 twice. The earlier restoration trial in this build started with an already contaminated draft. The restoration itself preserved that text. See delivery.csv, supplement.csv and summary.csv. Offline status and reconnect were browser signals with external requests blocked throughout. Thread counts are local UI observations, with no real backend.

## Checks and limitations

Run survey.py, probe.py, probe.py show button, reconnect.py, compose.py, score.py, supplement.py, delivery.py, and summary.py with offline Playwright and Edge. The two controls using a shared editor required stored inactive field reads. See special.py. The hidden Restore control needed Preview first in one build. Failed selector traces are retained separately. The successful trials use the visible sequence. Replay images come from unmodified top-level apps, while live previews use sandboxed practice storage.

All 24 width checks showed no page-level overflow or startup error. Inner clipping and visual preference are unscored. Verified 42 replay entries per side at 390 and 1280 px, totaling 672 image, caption and fit checks. Eight fullscreen cycles and eight separate-tab Send tests passed. Partial submit, revisions, persistence, flags, failure and retry passed against a disposable database. No replay errors recorded.

Mean input and output were 18,211.5 and 14,071.75 tokens for controls, 18,472.5 and 19,240.25 with assistance. That is 261 extra input tokens and about 37% more output. One brief and four builds per condition are exploratory.
