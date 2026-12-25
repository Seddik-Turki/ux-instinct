# Scrolling during a 3D drag

[Plain vs 2.18.18](http://127.0.0.1:48731/463/Review) · [Two revisions](http://127.0.0.1:48731/463/Revision)

All 12 original Foldline apps had a matched initial drag and stationary baseline. Five introduced a jump over three degrees on the first pixel after a wheel movement. Four assisted builds shifted with the page, by 45 to 120 px. The one plain build showed a smaller 5° jump with zero page offset. The initial angle drift reproduced in each of the five independent reruns. All eight assisted apps recovered on Escape and late release. No plain app passed that cancellation check.

See protocol.md, evidence.py, metrics.py, resize/metrics.csv, repeat.py and repeat/repeat.json. A wheel event alone does not establish the cause. Study 464 tests one intervention. The review includes the first runs and uses existing apps with native replay captures. Both galleries passed checks on 16 views and 128 replay screenshots each, including desktop fullscreen and separate tabs. The voting tests used temporary storage.
