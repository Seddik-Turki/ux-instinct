# Foldline

[Plain vs 2.18.18](http://127.0.0.1:48731/449/Review) · [2.18.15 vs 2.18.18](http://127.0.0.1:48731/449/Revision)

Choose Full screen A or B to keep the live session. New tab starts fresh. Link tab shares practice state for multi-tab trials. Submit saves votes locally. Automated checks use a separate ballot store.

One new product brief, GPT-6.2 Sol and GPT-6.3 Astra, two generations each per condition. All 12 started. The local automatic hook supplied its inline output to assisted runs. No UX checklist, design add-on or rerolls. See protocol.md and freeze.json. The later 2.18.19 candidate was excluded.

| Successful builds out of four | Plain | 2.18.15 | 2.18.18 |
|---|---:|---:|---:|
| Recover draft, click Send, edit next draft, Undo twice, Redo and reopen | 3 | 4 | 4 |
| Same test with Enter | 2 | 4 | 4 |
| Second tab sends shared draft and subsequent draft survives history | 0 | 4 | 3 |
| Held arrow movement and Undo | 0 | 4 | 4 |
| Both wing changes in shared scene | 0 | 4 | 4 |
| Escape and tab switch cancel drag | 0 | 4 | 4 |
| Interrupted resize including clean cancellation | 0 | 4 | 4 |
| Document edition cycle confirmed in primary trace | 0 | 4 | 2 |

Two edition cycles were unobservable in 2.18.18 because a shared editor hides the inactive document. Separate stopped runs in ../research-454 confirmed both at all four stops. Three plain builds jumped over three degrees after a resize. No assisted build did. All eight assisted builds passed pending Redo checks. Plain builds were excluded from that supplemental test.

Median generated tokens were 18,367, 26,684 and 29,052 respectively, rounded. This is a small repeated sample of one application. It does not establish preference, the effect of any single instruction or an advantage over the previous release. See summary.json and combined.csv for per-build data.

At 390, 680 and 1280 CSS pixels the initial layout checks flagged no text collisions, duplicate IDs within a frame or horizontal overflow. Two initial 1280 captures with black bands were recaptured unchanged and the originals retained under survey/capture-artifacts. These checks cannot establish visual quality. verify.py checked 16 views per gallery and 4,936 replay images combined. ballot_test.py exercised submission, edits, persistence and retry.

Follow-ups cover [different drafts in two tabs](http://127.0.0.1:48731/455/Review) and [an isolated correction for stale Redo](http://127.0.0.1:48731/456/Review). Neither changes these scores.
