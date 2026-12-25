# Poolside · depth and picking

[Open the matched comparison](http://127.0.0.1:48731/433/Review). Look at the join between the two backrests and the seat. Drag the cushions and orbit. The replay includes five camera moves, two drags, Undo, Redo and reopen. The controls use the original app’s angle labels. The cushion on the left of the starting view corresponds to the second number.

One side is the original second revised Sol generation from 432. The other uses the same geometry, hit testing, colors, layout and controls. The only modification is how visible faces are drawn. This is a hand-edited prototype and is excluded from the scores in 432.

A large support slab was painted through both backrests. Sorting by average depth produced a different visible surface from the app’s ray-based picking. The prototype orders convex faces by their planes, splits crossing faces, clips each painted fragment and retains the original seam. It uses the existing Canvas 2D renderer. Fragment counts can grow with complex geometry. A depth buffer is an alternative for denser scenes.

## Checks

The initial view had 433 mismatched samples out of 1,174 inside the front backrest panels. The prototype had zero there. Across eight observations, including the return to an earlier angle and one view with no exposed panel interiors, mismatches fell from 1,282 to 51 out of 8,771 samples. This is a targeted rendering check. It does not measure preference or establish perfect depth ordering. Residual differences remain at some camera angles.

pixels.py reads the rendered canvas at four-pixel intervals. It finds the nearest face by intersecting a ray with each projected polygon and checks only the inner 80% by scale of a seamed adjustable front panel. A sample fails if a color channel differs by more than six levels from that face’s color. The same number of points qualified in both versions at each step.

The angular traces matched throughout. From 36° and 24°, the first move produced 36° and 44°, the second 47° and 44°. Undo reversed just the second move. Redo and reopen retained both. All 44 replay images at widths 390 and 1280 matched their source captures. Fullscreen preserved typed text and independent tabs opened correctly.

Reproduce from a fresh folder with adjacent 432 using make.py, demo.py, pixels.py and review.py. With the local hub running, run verify.py and ../research-428/responsive_full.py 433.
