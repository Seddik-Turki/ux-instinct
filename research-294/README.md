# A held arrow after focus returns

[Live Daybreak comparison](http://127.0.0.1:48731/284/Review) · [Measurements](focus.csv) · [Companion title test](../research-293/README.md)

Use a fresh copy and click the blue pedestal. Hold Right. Give the Back camera button focus while the key is held. Click the pedestal again before releasing the arrow. Wait for another repeated keydown. Release, tap Right once and undo twice.

In Edge the harness gives the button focus directly without activating the camera. It checks trusted key events and the repeat flag. All eight builds left the object still while the camera control had focus. All four controls continued moving on the next repeat when the scene regained focus. All four 2.17.66 builds waited for a new press. All eight accepted the next fresh press. Only the four assisted builds restored first the held-key endpoint, then the original position, with two Undos.

Run transfer.py in 293 and repeat.py then report.py here with Playwright, Edge and Pillow. The gallery contains the same eight original interactive apps. These two extra sequences are local measurements, with no new generation or design vote. Browser-dispatched key repeats approximate holding a physical key.
