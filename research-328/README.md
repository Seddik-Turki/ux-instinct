# Canopy · resize while dragging after a free orbit

[Replay and live comparisons](http://127.0.0.1:48731/328/Review) · [Measurements](comparison.csv)

Open Resize replay. Go from Pause to Move 2 px. Toggle between resizing and keeping the original width. Left and Right work on the six step buttons. Fullscreen and the separate tab are available for live practice.

These are the eight existing apps in study 310, four unassisted and four with 2.17.72. Each app was opened in two fresh Edge contexts. Repeat the rightward free orbit from study 320, identify the blue planter, drag 65 pixels left and 15 down and hold. In one run reduce viewport width by 160 pixels. In the other leave it unchanged. Then move two pixels right, release, undo, redo and reload. The browser events and coordinates are recorded per build.

All apps held their preview through the pause. The first pointer movement after resize displaced the planter 2.10–3.37 m in the four controls, versus 0.04–0.09 m at unchanged width. All four assisted builds showed the same movement at both widths at their displayed precision (0.04–0.07 m). They also restored the original pose on Undo, the drop on Redo and the drop on reload. None of the controls passed that full sequence. This is a single brief and camera gesture with existing builds. It does not isolate the effect of an individual sentence in the skill or establish behavior at other angles.

Run resize.py with Edge and Playwright, make.py, compare.py, qa_setup.py, verify.py --prep and verify.py. 192 served checks across both review widths confirmed original frame captures, inventory coordinates, dimensions and keyboard operation. ballot_test.py uses a disposable inbox. ../review-hub/fullscreen_test.py 328 passed.
