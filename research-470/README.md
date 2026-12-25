# Beamroom interrupted work

[Blind comparison](http://127.0.0.1:48731/470/Review) · [Earlier guidance compared with 2.18.21](http://127.0.0.1:48731/470/Revision)

Choose Full screen A or B for the live app and Escape to return. New tab opens a clean independent copy. Link tab opens a shared practice view. Replay tests shows two matched paths. Submit saves votes on this PC.

We reused the 12 frozen study 462 builds, two generations each from Astra 6.3 and Sol 6.2 per arm. This is extra testing on one brief. It gives no independent design preference or model ranking. No new generation or skill change.

| After the interruption and another edit | Plain | 2.18.18 | 2.18.21 |
|---|---:|---:|---:|
| Door reset on return and remained reset through release and fresh visits | 0/3 | 4/4 | 4/4 |
| Rigging marker present | 2/4 | 4/4 | 4/4 |
| Lighting plan marker present | 2/4 | 4/4 | 4/4 |
| Draft marker present and unsent | 1/4 | 4/4 | 4/4 |

One plain build failed to render the 3D scene. Its text tests count. One earlier build raised five null history errors across the two paths despite surviving markers. A marker does not establish full document integrity.

The rigging losses were already present when pausing. Both plain plan failures repeated. In the eight extra close-order traces, closing the rigging tab last kept only its note in both affected plain builds. Closing the plan tab last kept the plan and lost the note. One plain build never persisted the draft. Both corresponding 2.18.21 builds kept all three markers in both orders. See close-order.json for local storage before closing, between closes and on a fresh visit. The skill already covers scoped writes on close. These data support retaining that advice.

Use trial.py, repeat.py, close_order.py, evidence.py and summary.py with offline Playwright in Edge. The main trial uses genuine visibility events, pointer movement and late release. The extra closure test adds a 450 ms gap. Recordings use the unchanged apps. Practice previews use simulated storage. comparison.py creates fresh galleries only. steps.py and steps.py Revision verified both sides at 390 and 1280 px, desktop fullscreen state retention and clean new tabs. ballot_test.py used temporary storage. verify.py checked all 320 embedded images and captions. No production votes created.
