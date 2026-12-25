# Does the scroll correction transfer to a second app?

[Interactive comparison](http://127.0.0.1:48731/467/Review). Replay tests show a left barn door in Beamroom. Select Move one pixel and switch sides with Left and Right. The two versions differ only in how they account for a change in viewport position. No model outputs or study scores were edited.

In two trials each, after the page moved 49 px, a one-pixel pointer movement turned the original door 41°. A 24 px shift led to 35°. The correction produced 1° in all of these trials, matching the stationary baseline. Both ordinary releases and Escape followed by a late release persisted the expected corrected angles on reopening. The original code persisted the offset angle on ordinary release. The other door was unchanged in every run.

This applies the approach from study 464 to an independently generated implementation. trial.py translates the last client sample into the current canvas coordinates and adjusts the grip offset before computing the new ray. The slider code and native scrolling stay intact. This tests one desktop browser and pure translation. Changes in scale, camera and rotation may require another solution.

results.py checks image hashes, source hashes, event order and resulting pose. metrics.json records path, scroll, original and adjusted drift and agreement after reversal. publish467.py built the page. verify.py exercised both sides at two viewport sizes, fullscreen draft persistence, independent new tabs, keyboard navigation and all 224 replay image and caption checks.
