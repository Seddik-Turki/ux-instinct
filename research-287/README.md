# What does Right mean after rotating the camera?

[Live A/B and recorded views](http://127.0.0.1:48731/284/Review) · [Measurements](views.csv)

Choose Front, Right, Back or Left under Press Right four times. Compare the before and after frames. The axis values and motion on the screen answer different questions. In Back view a world-space increase in X can look like a leftward step.

Each view starts in a separate Edge context. Click the blue object in the scene. Use four distinct presses of Right. Capture both frames, the median location of blue pixels in the viewport and all three positions. A movement must affect Cobalt alone. Screen-right means more than two pixels horizontally to the right and more horizontal than vertical travel. The blue-area check can flag color changes unrelated to movement. Keep the raw uncertain category.

Both Sol controls moved in world X. Each responded as expected from the front, moved vertically from either side and moved left from the back. The four assisted apps moved right in 15 of 16 measured views under the automatic criteria. A focus outline changed the number of blue pixels in the remaining Sol back view. Manual review of [before](show1-sol-nudge.Back.before.jpg) and [after](show1-sol-nudge.Back.after.jpg) shows the pedestal moving right by about 26 pixels. Its X coordinate fell from 0.10 m to −0.30 m. The automated result stays uncertain.

This is a screen-relative movement convention for direct manipulation. A CAD editor can intentionally use fixed world axes. The brief did not specify which convention to use. Four camera views of one build are dependent measures.

Run camera.py then report.py with the same local Edge and Playwright setup as study 284.
