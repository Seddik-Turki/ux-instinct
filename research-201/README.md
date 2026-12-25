# Joinery · Redo after an interrupted drag

[Interactive review](http://127.0.0.1:48731/201/Review) · [Data](results.csv)

Move the workbench with Right and undo. Drag the cabinet. Interrupt the drag or finish it normally. Select the workbench and redo, undo, redo. Check all three positions. A completed drag should replace the old redo path. A cancelled drag should preserve it.

| Condition | Without | 2.17.39 | Without among apps with working keyboard baseline |
|---|---:|---:|---:|
| No drag | 2/4 | 4/4 | 2/2 |
| Escape | 2/4 | 4/4 | 2/2 |
| Focus leaves | 0/4 | 4/4 | 0/2 |
| Capture lost | 0/4 | 4/4 | 0/2 |
| Complete drag | 2/4 | 4/4 | 2/2 |

Both unaided Sol builds failed to undo the initial arrow tap. Only the two unaided Astra apps provide a baseline for isolating the effect of interruption. Both recovered after Escape. The focus and capture tests separated the arms more clearly. Reload is scored separately. The restored column checks against actual positions just before reload. The persist column also requires the intended history and final pose. Use summary.py to verify and calculate results.

All eight capture runs recorded trusted lostpointercapture before pointerup after scripted release. Focus moved to another document for blur. Edge only. All eight apps are from study 191. Avoid double-counting design votes. All 1,952 replay rows matched. Movement checks passed in 16 live panels. A disposable ballot passed submission, editing, persistence and retry.
