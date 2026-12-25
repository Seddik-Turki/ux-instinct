# When a canvas compass covers the drag instructions

[Try both sides](http://127.0.0.1:48731/276/Review) · [Original at 600](original-600.jpg) · [Adjusted at 600](adjusted-600.jpg)

The second unassisted Astra museum app from 270 places an HTML hint and canvas compass in the same corner. At 581 through 800 CSS pixels the hint starts 22 pixels from the left. Only the intermediate rule was adjusted. It now starts at 110 pixels and reduces the gap between the two parts of the hint. The smaller phone breakpoint still takes precedence.

The original collided at eight of 17 tested widths. The local adjustment cleared the projected compass bounds and zoom control in all 17. At 600 pixels the gap before the zoom control was 26.44 pixels. The live gallery verified both sides at 600 in Orbit and all four preset views. The measurement uses the compass radius plus label allowance. Actual typography and translations can require more space.

Run build.py, compare.py, live.py and ballot_test.py with Edge, Playwright and Pillow. The live page supports Split width. The output files are separate from the original scores. Submit tests used a disposable database.
