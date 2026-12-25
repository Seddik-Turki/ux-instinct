# Foley editor startup diagnostic

[Compare the two pages](http://127.0.0.1:48731/233/Review)

The first assisted Astra build in 232 placed a strict-mode directive inside a function with a destructured parameter. Edge stopped during parsing. The page showed no project buttons and no live editors. The copy accepts a single parameter and destructures it inside the function body. No interaction logic changed.

In Edge the copy exposed three projects and two editors. It passed the offline send handoff, plus chat and brief history after switching projects with shortcuts and browser commands. These are single diagnostic runs. All four preview checks matched on phone and desktop. The original startup failure remains in study 232 and this page is outside the benchmark.

Use strict.py, compare.py and live.py. The single-comparison ballot test expects the precise startup exception from the original pane while testing the surrounding review form.
