# Inkroom · Long job names

[Blind review](http://127.0.0.1:48731/138/Review) and [previous vs revised](http://127.0.0.1:48731/138/Revision). Expand the task, choose 900 px · Long name and select either screenshot to enlarge it. Escape closes it. The comparison includes live apps and saves submitted choices locally.

This is an additional layout check on the twelve study 135 builds, including the same historical controls. Each job received a draft, an offline state and a new title. The spaced title is 49 characters and the unbroken label is 46. All 24 trials displayed the new title in the document and retained the draft. This check does not imply the full title remained readable.

One unassisted Sol build showed its sidebar label across the heading at 900 pixels. It reproduced with both titles on a second pass. The page had zero horizontal overflow. The other unassisted Sol build overflowed by 81 pixels at 320 and 118 pixels at 900 with the unbroken label. An offline notice also temporarily obscured print details in one Astra control at 320. Treat transient notices separately from persistent collisions.

One 2.17.23 build overflowed by 74 pixels at 320 with either title. The four 2.17.24 builds had no measured outer text intersections or horizontal page overflow across the eight title and width combinations per build. Clipping, small type and truncation still require human review. The detector excludes text inside inputs, embedded documents, SVG and canvas.

The original Astra control probes accidentally targeted the quantity input after leaving title edit mode. The invalid logs are preserved. Corrected probes commit the title with Enter. No generated app was changed. Run stress.py and repeat.py with each arm name. Run wide.py, wide_build.py and wide_verify.py in order with the adjacent studies and local hub present. The 900-pixel gallery captures are from the separate repeat. Both galleries passed 128 image comparisons in total and disposable Submit tests. No votes included.
