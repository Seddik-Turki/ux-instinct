# Leafpress · Travel guide production

Start with [plain vs automatic](http://127.0.0.1:48731/491/Review). The other two galleries compare [plain vs expanded](http://127.0.0.1:48731/488/Review) and [automatic vs expanded](http://127.0.0.1:48731/488/Revision). Each uses four matched pairs. Repeated designs across galleries may influence later votes. Judge the design first. Full screen keeps the current app. New tab starts separately. Link tab shares practice state. Submit saves votes locally.

## What changed

The untouched brief in brief.txt originally triggered only chat on 2.18.27. The 2.18.28 candidate in study 489 recognizes a flap dragged about a fold and plural texts in a restoration request. The brief helped develop the router and cannot independently validate activation. The freeze preceded all app generation. The code-only jobs used no optional tools or other design skills. Both guided conditions received the exact local hook output for the same brief. Expanded adds five matched paragraphs from commands.md via study.py. The expansion tests supplied guidance. It does not show whether an agent would seek out or read it.

## Results

Four builds per column, two each on Astra 6.3 and Sol 6.2. No rerolls. Each held Send path must pass twice, including reopening. Each document case includes two edit orders and two closing orders. An ordinary click and a held click across tabs are separate tests.

| Builds passing out of four | Plain | Automatic | Expanded |
|---|---:|---:|---:|
| Send one ordinary message | 4 | 4 | 4 |
| Undo twice, redo the new draft only and reopen | 0 | 4 | 4 |
| Hold Send through idle tab visit, shared draft and one durable copy | 1 | 4 | 2 |
| Hold Send through replacement, retain new draft and require a fresh click | 0 | 2 | 4 |
| Both held Send cases | 0 | 2 | 2 |
| Both fields intact after Undo, Redo and reopening across tabs | 0 | 4 | 4 |
| Arrow adjustment and physical drag individually | 4 | 4 | 4 |
| Remote arrow survives interrupted drag | 0 | 4 | 4 |
| Held arrow undone as one movement | 0 | 4 | 4 |
| Undo and Redo preserve the other flap's remote edit | 0 | 4 | 4 |
| Guidance length in characters | 0 | 1,449 | 2,974 |
| Median generated tokens | 18,657.5 | 26,330.5 | 27,994 |

All four plain builds sent the old text on release when the peer changed it. None reflected that change in the first tab before release. In automatic mode, one app sent the replacement on both attempts and one sent the original despite the remote update. The [matched prototype](http://127.0.0.1:48731/490/Review) tests the first failure separately. In expanded mode, both Sol apps canceled the idle click on both attempts. No replacement was sent without a new click in that group. Intentional cancellation can be reasonable but did not pass the idle-click contract. The sample is too small to rank models, estimate real-world frequency or infer that longer guidance is generally better. Keep the short automatic default.

All 48 editing trials appeared successful through Redo. The 16 plain trials lost one field on reopen. Each assisted group preserved both fields in all 16 trials. Some builds used separate specification inputs. For these we edited the production notes or finish field. Scores compare all text in both targeted controls. The flap grip was selected manually from each desktop view.

## Review fidelity

Tests ran in local Edge with offline synthetic apps. The phone and split sizes are desktop viewports. Replays use real tabs and browser storage. Live previews emulate storage and remain sandboxed. One expanded build called a parent editor method directly. The opaque-origin live sandbox blocked this, so adapter.py translates that build's editor calls to source-checked messages. Scored originals and replay evidence are untouched. The initial failing preview is archived separately. The live adaptation may change timing. bridge_test.py verified typing, Undo, Redo and Send with Enter, Space and click at 390 and 1280 CSS pixels.

All 36 startup captures fit horizontally. Automated line boxes intersected in two plain apps with rotated covers. Phone inspection found small artwork text and truncated navigation, without a clear collision. These checks do not establish aesthetic preference. All 24 narrow chat trials sent a long reference once with no detected text intersections or document or chat overflow.

## Reproduction

Use inspect_builds.py, metrics.py, edit_score.py, motion_score.py, press_score.py, audit.py and layout_check.py against the saved evidence. See scores.csv, edit_score.csv, motion_score.csv and metrics.csv. The original generation scripts prevent duplicate attempts. steps.py and ballot_test.py check the local galleries and a disposable vote database. verify.py matched 880 embedded images on each of the three pages, with study 491 providing the plain vs automatic page. Desktop checks include fullscreen state retention and independent tabs. Each gallery is about 123 to 125 MB as it contains the recordings.
