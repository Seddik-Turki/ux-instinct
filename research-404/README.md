# Knuckle · blind transfer benchmark

[Open the four interactive pairs](http://127.0.0.1:48731/404/Review). Use Full screen for the live state, the adjacent arrow for a clean separate tab or Link tab to share a side's practice data. Submit saves votes locally. Replay includes two arm drags, angles after orbit, focus interruption, notes and messaging. Vote before reading results.

## Study

The brief was new to the frozen 2.18.4 candidate. Two runs per arm for each of GPT-6.3 Astra and GPT-6.2 Sol. Eight unique generated apps, no design add-on, no tools, no retries. The automatic inline hook selected existing 3D guidance with a chat clause, 1291 characters. The recently revised multi-field writing cue did not run. Differences cannot be attributed to that particular edit. See brief.txt, protocol.md, methods.md, freeze.json and revised.txt. No global installation.

| Edge task | Control | Assisted |
| --- | ---: | ---: |
| Start and commit an independent drag on each arm | 4/4 | 4/4 |
| Move camera without changing either joint | 4/4 | 4/4 |
| Escape during either arm drag, late motion, release and reload | 0/4 | 4/4 |
| Escape after upper-arm movement from an angled view | 0/4 | 4/4 |
| Undo then redo each committed drag | 0/4 | 4/4 |
| Nudge with an arrow key | 4/4 | 4/4 |
| Undo a held key as one step and redo it | 0/4 | 4/4 |
| Undo a rationale edit in isolation | 4/4 | 4/4 |
| Undo just the rationale after typing into all three fields | 0/4 | 4/4 |
| Recover all four saved note fields across two prototypes | 4/4 | 4/4 |
| Recover both unsent chat drafts after tab closure | 3/4 | 4/4 |
| Show second-tab delivery and clear matching draft in first tab | 0/4 | 4/4 |

Each assisted app also preserved the Redo operation when focus left mid-drag. No controls reached that step because initial Undo failed. Only loss of focus was confirmed. Edge did not report a hidden document. One control lost the newer draft after an older send. Three controls showed a sent message that did not survive reopening in the newer-typing test. Three assisted apps kept both the delivered old version and newer unsent text. One updated the second composer before the attempted old Send, so the click was skipped. No test observed an unintended send of the newer text.

Mean reported input/output token counts were 18,264.5/19,207.25 for controls and 18,541.5/24,225 with assistance. That is 277 additional input tokens and 26.1% more output. Tool traces were empty. See usage.csv.

## Limits

One brief and four samples per arm are exploratory evidence. No visual preference or production reliability claim follows. Screenshots at 1280, 680 and 390 CSS pixels showed no page-level horizontal overflow. This does not exclude inner clipping, label collisions or issues at other widths. Side-view degrees may describe different axes between implementations. Numeric tests compare each app with itself.

See summary.csv, motion.csv, audit.csv, survey/, checks/ and pilot/. Browser tests use isolated local contexts. Do not combine scores with the earlier Relay retests as though all applications were independent held-out trials.

## Review QA

Verified 70 replay entries per side across eight apps at two widths (1120 image, caption and fit checks). No replay page errors recorded. Eight fullscreen entries and exits restored prior frame state. Eight independent tabs had no opener and supported typing and Send. Partial submission, update, persistence, flags, failure and retry passed against a temporary local database. See revision-checks.json, allFull.json and tabChecks.json.
