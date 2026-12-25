# Poolside · cross-tab editing

[Plain vs revised](http://127.0.0.1:48731/432/Review) · [Earlier vs revised](http://127.0.0.1:48731/432/Revision) · [Separate depth experiment](http://127.0.0.1:48731/433/Review)

Start with design in the first gallery. Rate before opening replay. Full screen preserves edits and Escape returns. New tab opens an independent copy. Link tab opens a second view sharing practice storage. Submit votes saves locally. The revised apps appear in both galleries. Recognition can influence the second vote.

## Findings

One new synthetic twin-lounger studio, two runs per model per arm. The 12 hosted builds used GPT-6.3 Astra and GPT-6.2 Sol with no additional design skill. No retries or discarded outputs. The app brief requested localStorage without prescribing tab handling, Undo behavior or keyboard gestures. The hook added 1,341 characters in 2.18.12 and 1,444 in 2.18.13. A 103-character addition about independent field and part updates was the only change to the injected guidance here.

| End-to-end browser check | Plain | 2.18.12 | 2.18.13 |
|---|---:|---:|---:|
| Both writing changes in the reopened project | 0/4 | 0/4 | 4/4 |
| Both texts, moved backrest and one message | 0/4 | 0/4 | 4/4 |
| Two independent backrest edits, local Undo, Redo, reopen | 0/4 | 0/4 | 4/4 |
| Remote Send clears draft, new draft survives Undo twice and Redo | 0/4 | 4/4 | 4/4 |
| Restore both fields, type, Undo twice and Redo twice | 0/3 available | 4/4 | 4/4 |
| Right arrow tap and hold undo separately | 0/4 | 3/4 | 3/4 |
| Up arrow tap and hold undo separately | 0/4 | 4/4 | 4/4 |
| Escape cancels a live drag through late release and reload | 0/4 | 4/4 | 4/4 |
| Leaving the tab cancels a live drag through late release and reload | 0/4 | 4/4 | 4/4 |

All four controls inherited the draft and later resurfaced already-sent text. One control offered separate field editions, so the paired restore test was unavailable. The three others restored both texts successfully before failing the subsequent history sequence. In one Astra build in each assisted group, horizontal arrows selected the backrest. Up adjusted it. The Up trial was added after inspection and applied to every build.

All 36 viewport observations at widths 390, 680 and 1280 passed the page-width check. That check missed visible 3D occlusion issues, including structural elements appearing over upholstery in the Sol renders. A separate [matched prototype](../research-433/README.md) changes only the draw order and clipping. It is excluded from these scores. No design preferences were inferred.

The hosted totals were 73,096 input and 77,451 output tokens for plain, 73,002 and 97,371 for prior, 73,096 and 92,275 for revised. These include environment overhead. The new sample used about 19% more output than plain. Small samples and one scenario limit generalization.

## Reproduction

See [frozen protocol](protocol.md), [measurement notes](method.md), [combined results](combined.csv) and [candidate](../research-431/README.md). From this directory with the adjacent studies available, run inspect_builds.py, survey.py, check.py, vertical.py, extras.py and preview_check.py with Playwright and Edge. Then run assess.py, secondary.py and aggregate.py. Use a clean output folder for review432.py. The gallery build refuses to replace an existing ballot. Run steps.py with and without Revision, ballot_test.py, then verify.py. No hosted runs are required to replay the stored evidence.

A preview-only guard in adapter.py lets the first prior Astra build wait for a valid projection on initial layout in a sandbox. All native tests used the original generated files. Early selector failures remain as .issue records. Final evidence requires complete hash-verified captures. The original text and backrest positions are measured separately from human votes.

Both galleries passed 1,824 replay checks in total at phone and desktop widths, including 1,808 images and 16 unavailable steps. All 16 desktop sides preserved an edited field in fullscreen and opened a clean independent tab. Both galleries passed partial submission, update, persistence, retry and new-ballot checks using a temporary database. See [verification](verified.json).
