# Bayline · Held keys

[No skill vs revised](http://127.0.0.1:48731/117/Review) · [Earlier vs revised](http://127.0.0.1:48731/117/Revision)

Bayline follow-up on 2.17.18. Generate four new builds with the same prompt and settings, two per model, no extra design skill. Pair with all four previous unassisted builds and all four previous 2.17.16 builds from 114, by model and ordinal. Historical comparators. Development test, not an independent holdout. No quality retries. Primary test after selection by list: hold Right for seven keydowns, release, undo once to the starting position, redo once to the final position, tap Left twice, undo each individually. Require multiple increments on the hold. Separately test blur while held, native title selection, drag cancellation, Tab, phone layout and the live blind comparisons.


| Test | No skill | Earlier | Revised |
|---|---:|---:|---:|
| Repeats move | 4/4 | 4/4 | 4/4 |
| One undo for hold | 0/4 | 0/4 | 4/4 |
| Redo full end position | 0/4 | 4/4 | 4/4 |
| Two separate taps | 0/4 | 4/4 | 4/4 |
| All steps | 0/4 | 0/4 | 4/4 |
| All steps after blur with keyup missing | 0/4 | 0/4 | 4/4 |
| Native title selection | 4/4 | 4/4 | 4/4 |
| Tab then Right | 3/4 | 4/4 | 4/4 |

The first test records actual coordinates after the first keydown and six repeat events. One Undo must return the kiln to its starting location. Redo must return to the final location. Two separate taps are then undone in reverse order. Partial undo can pass redo alone. The blur test dispatches window blur after movement and withholds keyup until after the history checks. It is a simulation. The native title test replaces one character using Shift+Left while keeping the kiln in place.

The prior builds are from 114. Control means no skill, prior means 2.17.16 and nudge means 2.17.18. Results are from two samples per model per condition on this one brief. No live installation and no extra design skill. The hosted builds received local hook output inline. This tests routing and implementation, not skill discovery. Each live comparison was checked at phone and desktop widths. Standalone galleries contain the builds. Submit needs the local review hub. Reproduction scripts use neighboring research directories. No votes included.

## Visual checks and limitations

At 390, 600 and 1280 pixels each new app was checked in two views. The Sol first run produced overlapping DOM boxes for the screen-reader-only words “X coordinate” and “Z coordinate”. Its split-pane screenshot shows separated visible X and Z values. No overlap was confirmed from that warning. Measurements do not establish visual preference.

Some hosted attempts included unsuccessful local tool calls. All four returned complete inline apps. They were retained without retries. The automatic guidance was already supplied from the local hook. The benchmark measures the resulting behavior, not installation discovery.
In live galleries, 15 of 16 revised panel trials moved repeatedly and returned to the start on Undo. One desktop split-pane trial recorded no movement. All six follow-ups at that width passed. The first failure remains in liveRevision.json. The cause is unresolved. These runs are separate from the standalone tests above.
