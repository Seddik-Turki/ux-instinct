# Can you read the controls as the camera moves?

[Five interactive comparisons](http://127.0.0.1:48731/221/Review)

Use Solo on desktop to see all of the labels. Rotate the room away from its initial angle. Compare whether the camera instructions and measurements remain readable and how well they fit the overall design.

Each pair reuses one app from study 213. Only the CSS of existing text and its backing changes. Four variants darken existing text. One places a small dark backing behind the orbit instruction over a variable floor. These are targeted local edits. The gallery contains no new model generations and must be excluded from the skill win rate.

The general probe in study 218 measures opaque DOM text over the scene at 1280 pixels. It compares normal, transparent-text and restored screenshots, ignoring unstable rectangles. A warning requires more than ten changed pixels with estimated foreground/background contrast below 4.5. This is an exploratory screen. It skips transparent text, canvas-drawn text, unstable footage and some overlapping elements. It cannot prove accessibility.

In the default pose 13 flagged labels across five apps fell below the warning threshold after the changes. All original warnings across four additional camera presets were also rechecked. All 20 live panel checks at 390 and 1280 pixels loaded the expected style and rendered a changed camera view. Disposable submission tests passed.

Reproduce from this directory using contrast.py, pair.py, verify.py and ballot_test.py with the local review hub and sibling studies present. The measurements use the same CSS injected in isolated Edge sessions. Original app files remain unchanged.
