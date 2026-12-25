# Pinwheel · Does the toolbar work?

[Toolbar comparison](http://127.0.0.1:48731/351/Review) · [Editor comparison](http://127.0.0.1:48731/348/Review) · [Original blind study](http://127.0.0.1:48731/347/Review)

In top view drag the blue panel, then try the toolbar buttons for Undo, Redo and Reset camera. The two copies already have the same editor fixes from 348. One also prefixes the SVG symbol IDs for those three controls and updates the matching use references. The app logic, design and visible labels are unchanged. This is a diagnostic pair. Its votes are separate from skill results.

The original 347 viewer passed the keyboard undo and redo probes. An inventory of rendered IDs found five collisions between SVG symbols and ordinary controls. In fresh offline Edge sessions the original and the two-ID repair each failed all three toolbar actions. The five-ID repair restored all three. In the repaired copy the blue leaf went from 165° to 134°, back to 165° and again to 134°. The two other angles stayed fixed. Reset left top view. This test does not establish the exact camera coordinates after Reset.

Run toolbar_test.py for the three native copies. Run make_pair.py to derive the gallery, then live.py and ../review-hub/fullscreen_test.py 351. Both independent tabs reproduced the measured behavior and fullscreen passed at 390 and 1280 pixels. Original study files remain unchanged.
