# Knuckle · resize during a drag

[Try the blind comparisons](http://127.0.0.1:48731/406/Review). Choose Replay tests, Upper arm · Widen, then compare Resize to 1600 px with Same pointer position. Repeat for the lower arm and the fixed window. Full screen retains the live frame. New tab starts clean. Submit saves votes locally.

## Method

Eight original apps from 404, two repetitions per arm and model. GPT-6.3 Astra and GPT-6.2 Sol. Frozen UX Instinct 2.18.4, automatically selected. This is a follow-up on one brief. No new generation, visual preference scores or independent application samples. See protocol.md for thresholds. A resize can alter projection, so the comparison checks displayed joint angles within the same build. A browser window width change does not reproduce every fullscreen event.

Run trials.py, audit.py, prepare.py and gallery_build.py in that order in an empty study copy with the adjacent 404 and 405 sources. Use offline Playwright and Pillow with Edge and Python UTF-8. Evidence is in captures and results.csv. The jump column measures distance to the nearer of the preview and initial pose, so it can understate the raw jump. The excess column compares the 2 px input against its fixed counterpart.

## Results

Across 32 trials, two of four controls jumped on both joints after widening. At the first identical pointer event, one changed by 3° and 7°, the other by 69° and 42°. No assisted app jumped. No fixed window jumped. No additional tiny-motion threshold failures occurred.

All four assisted apps returned to the initial pose after Escape, release and reopening in both conditions and on both joints. No control did. All eight retained both notes. One control dropped the unsent draft across both widths and both joints. Repeated trials share the same builds, so compare at the build level.

The largest jump repeated with trial order reversed in two fresh contexts. See repeat.py and repeat/. These two diagnostic runs are excluded from main counts.

## Review QA

All 512 replay image, caption and fit checks passed at 390 and 1280 px. All eight live frames entered and exited fullscreen and all eight independent tabs supported Send. Disposable ballot tests passed partial submission, update, persistence, flags, failure, retry and a fresh ballot. See revision-checks.json, allFull.json and tabChecks.json.
