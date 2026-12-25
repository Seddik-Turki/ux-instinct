# Bayline · Title and movement

[Blind comparison](http://127.0.0.1:48731/175/Review) · [Earlier vs later](http://127.0.0.1:48731/175/Revision)

Append Fine to the layout title. Select the kiln and move Right. Undo in the title first, then on the kiln. Redo in the same order. The title should revert without moving the kiln, and the kiln should return to its exact start on a single Undo.

| Test | Without | 2.17.16 | 2.17.18 |
|---|---:|---:|---:|
| Title Undo leaves movement intact | 4/4 | 4/4 | 4/4 |
| Full cycle after tap | 0/4 | 4/4 | 4/4 |
| Full cycle after five keydowns | 0/4 | 0/4 | 4/4 |

All apps isolated the title Undo. The difference is in movement history. The earlier version required multiple Undo actions for a hold. These are exploratory Edge tests of 12 frozen apps from one older 3D prompt in study 117. They do not measure the current candidate.

The two galleries matched 512 recorded rows and passed disposable vote checks. We tested live movement on 32 panels at 390 and 1280 px. Two side-by-side panels missed movement during the first automated attempt. Both worked in Solo with 250 ms between selection and movement. This retest changes width and timing, so the cause remains unresolved. Use Solo if either side is difficult to operate.

Reproduce using title.py, build.py and compare.py with the neighboring research folders and local hub. The archive contains both pages with embedded apps.
