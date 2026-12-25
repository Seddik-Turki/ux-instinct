# Where the arrow keys act

[Try the pair](http://127.0.0.1:48731/224/Review)

The second assisted Sol Orbit Hall build uses arrows to orbit the camera on the canvas and to move an exhibit in the inventory. The local copy gives a clicked exhibit the same movement controls as the inventory. Clicking the floor restores camera control. The help text describes the change.

Run context.py with Playwright and Edge. In two alternating passes the original moved the camera after an exhibit click in both runs. The copy nudged the object and restored its position with Undo and Redo in both. Floor orbit and inventory movement worked in both versions. This tests one proposed mapping for one editor. Existing camera shortcuts may be intentional.
