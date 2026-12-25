# Keyboard focus in the showroom

[Try the pair](http://127.0.0.1:48731/267/Review). Tab to Armchair, press Right, then click Armchair, click Front and press Right. Compare the coordinates.

This is a local intervention on the first Astra 6.3 control from round 264. The only change scopes arrow key dispatch to the focused card or canvas. The original moved the sofa on Tab and the selected chair while Front had focus. The adjusted version passed both checks. Both passed canvas, clicked list and title editing. The history checks use Ctrl+Z and Ctrl+Shift+Z.

Run build.py, compare.py, live.py and ballot_test.py with Playwright, Pillow and Edge. keys.json contains ten fresh-page checks. The gallery reproduced the differences on both sides at 390 and 1280 px. Submit tests used a temporary database. This pair measures an isolated fix and adds no samples to the model benchmark.
