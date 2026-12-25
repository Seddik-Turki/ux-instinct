# Canopy text coverage

Twelve unique apps across rounds 307 and 310. Four controls count once. Run alpha.py and clip.py with 307 then 310, followed by report.py for hash, browser error and count checks.

A DOM range intersection test missed partially hidden text. alpha.py checks the element over each visible alphanumeric character and flags unrelated backgrounds at opacity 0.7 or higher. None of 60 size checks flagged that condition. This is a heuristic. It does not cover every CSS effect, SVG, input value or in-canvas label.

clip.py compares character rectangle edges against ancestors with hidden or clipped overflow. One of 36 short windows had a flag. The dimensions in the first Astra control extend beyond the scene in the [568 px capture](clip/307-show1-astra-control.568.jpg). In spot.py the title ended at 128.83 px and the camera toolbar began at 134.68 px. The dimension line ended at 137 px against a canvas bottom of 131 px. The issue is vertical clipping, not an intersection with the heading.
