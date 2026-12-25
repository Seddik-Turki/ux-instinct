# Triptych · packaging review

[Open the blind comparisons](http://127.0.0.1:48731/414/Review)

Each side has Full screen and New tab. The first keeps the live app. Escape exits. The second loads a fresh copy in its own tab. Votes stay in the comparison tab. Use Submit to save locally. Rate the design before viewing the replay if you want a first impression.

## What to try

Click a cover, tap Right once and hold it. Undo twice. Drag the other cover and switch tabs before releasing. Save an edition, change both texts, fold the case and write to the printer. Restore the old writing and try Undo from inside the cover copy. Compare with the Arrow keys and Undo restoration replays.

## Results

Two repetitions each with GPT-6.3 Astra and GPT-6.2 Sol per condition. The same synthetic brief was given to all eight builds. A local inline hook automatically supplied 1,291 characters for the assisted runs. No additional design skill, generated app repairs or rerolls. The tests below count builds, with four per condition. They measure behavior in desktop Edge. The keyboard test was added during evaluation based on reviewer feedback.

| Observed outcome | No skill | 2.18.6 |
|---|---:|---:|
| Both covers moved independently | 4 | 4 |
| Tap and hold after a click gave two undoable cover movements and kept chat | 0 | 4 |
| Both cover drags supported Undo and Redo without changing the writing | 0 | 4 |
| Escape and switching tabs both cancelled a drag through release and reload | 0 | 4 |
| Undo affected only the focused text and Redo worked | 0 | 4 |
| Sent one message offline and retained a second draft across reopening, then sent it once | 3 | 4 |
| First save available after edits | 4 | 3 |
| Saved text pair restored together and survived reload, including a retry | 4 | 3 |
| Recovered both newer texts through a saved backup after reopening | 4 | 0 verified |
| Ctrl+Z from cover copy recovered both texts after restoring | 0 | 0 |

The motion gains came with a real loss in recovery. One assisted build shared a draft object with its saved edition, leaving Save disabled until reload. A different one exposed per-field saves. Restoring cover copy there left packing instructions changed. No assisted run demonstrated a recoverable backup through the tested controls. No claim about hidden storage or other recovery paths. A failed cover nudge can indicate arrows orbit the camera. The test specifically measures direct manipulation of the selected cover.

## Evidence

The brief, freeze, protocol and audit.csv describe this run. The checks directory contains browser captures and measurements. Each app has 63 replay positions, including repeated history views when no recovery was available. Calibration keeps the earlier paths for two small hinge movements and two orbit adjustments. One app needed its Orbit tool. Another needed a clear reverse path around the rotated cover. Page layout checks flag candidates for human inspection and cannot score aesthetics. The simulated offline test measures local state only. The sample is small and includes one product brief. Design preference remains unscored.


Replay verification covered 1,008 positions at 390 and 1280 px. All eight live fullscreen cycles and eight independent-tab message submissions passed. No page errors recorded during the replay sweep. A disposable ballot database passed partial submit, amendment, persistence, flags and failed-request retry tests.

All starting pages fit the viewport widths, but the screenshots show exceptions inside the scene. At 720 px the incense set dimensions cross the left panel in one assisted version. At 1280 px the top of one cover is cut off in both that version and a separate control. Review the camera framing and labels in Screen widths before drawing visual conclusions.
A second fullscreen test edited both writing fields and chat in split view, opened the live side fullscreen, continued typing and exited. All eight kept all three values and both angles, and returned to the initial iframe dimensions. See full-edits and live_edit.py.
