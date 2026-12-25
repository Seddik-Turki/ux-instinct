# Museum labels

[Live pair](http://127.0.0.1:48731/273/Review) · [Original phone view](original-False-0.jpg) · [Adjusted phone view](adjusted-False-0.jpg)

One local variant of the first assisted Astra 6.3 museum app from round 270. Project each exhibit into a conservative screen rectangle. Reserve the selection badge first. Test nearby positions above and to either side. Draw a leader line for a displaced badge. Omit a badge with no nearby opening, keeping the inventory available. Use the final location for picking. No original benchmark score changed.

The probe rendered eight angles at 320, 390, 768 and 1280 pixels, with the initial arrangement and a second placement beside the skull. The near arrangement sets scene coordinates directly. Inventory text in those diagnostic images is unchanged. A mask reconstructed from the app’s actual exhibit picking paths measures geometry beneath the inner 34 × 20 pixels of each badge. At least 12 mask pixels count as overlap. This proxy does not test every visible pixel or detect crossing leader lines.

| Measure across 64 states | Original | Vertical only | Nearby offsets |
|---|---:|---:|---:|
| Visible of 192 | 192 | 151 | 189 |
| Badge pairs intersecting | 6 | 0 | 0 |
| Badges covering geometry | 56 | 4 | 0 |
| Wrong hit at badge centre | 0 | 0 | 0 |

The three omitted badges occur at 1280. All six phone badge clicks in the live pair selected the right exhibit, Right moved it alone and Undo restored it. The extra cases are deterministic projections on one application. They do not establish model performance.

Run measure.py, compare.py, live.py and ballot_test.py with Edge, Playwright and Pillow. The instrumented probe copies remain separate from the gallery. first-build.py and first-measurements.json record the discarded vertical-only approach. Submit used a temporary database.
