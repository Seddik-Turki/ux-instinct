# Strata, round 270

[Blind review](http://127.0.0.1:48731/270/Review) · [Label placement](http://127.0.0.1:48731/273/Review) · [Compass clearance](http://127.0.0.1:48731/276/Review) · [Summary](summary.csv)

One new museum brief related to Orbit Hall. Two generations per arm per model on GPT-6.3 Astra and GPT-6.2 Sol, reversed order. The frozen 2.17.62 inline hook activated on all four assisted runs. The physical gallery matched a photo gallery topic. The 574-character hint therefore deferred extra checks to a tool call. Every recorded route command failed. The assisted results measure this fallback. Median uncached input 5,590.5 tokens with and 4,273.5 without. Median generated output 15,331 with and 15,498.5 without.

| Task | Without | With |
|---|---:|---:|
| Canvas click and Right moves planet | 4/4 | 4/4 |
| Same plus Undo and Redo | 0/4 | 4/4 |
| Inventory click and Right plus history | 0/4 | 3/4 |
| Tab then Right moves only planet | 3/4 | 2/4 |
| Same plus history | 0/4 | 2/4 |
| Title caret works | 4/4 | 4/4 |
| Stationary release after a page shift retains placement | 4/4 | 0/4 |
| Stable after two more pixels or a second shift | 0/4 | 0/4 |
| Resize cancellation | 0/4 | 3/4 |

No run held the intended placement through narrowing. All three cancellations retained the prior Redo and allowed a new gesture. All camera preset checks left positions unchanged. A history miss does not imply a failure to move.

The HTML and canvas layers overlapped in the second Astra control at 600 and 768. The second assisted Astra build raised 12 canvas warnings for the title on a projected wall. The isolated glyph masks had no intersecting ink pixels above alpha 16 in all 12 samples. The small type still warrants a visual judgment. No design winner inferred. See fit files, ink.json and the interactive design comparison.

Use Edge, Playwright and Pillow. Preserve the eight originals. Run scout.py, layout.py, legibility.py, exercise.py, shift.py, labels.py, split.py, camera_focus.py, double.py, resume.py, report.py, audit.py, shift_report.py, summarize.py and costs.py. Run ink.py for the title diagnostic. Rebuild with compare.py and verify using verify.py, visual_test.py, live.py and ballot_test.py. Verified 848 replay rows, 80 matched stills, 16 live pane and width combinations and disposable Submit. The five snapshot widths preserve the same A/B assignment as the live previews. Follow-up 275 reuses the controls.
