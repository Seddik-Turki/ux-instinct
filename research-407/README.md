# Knuckle · Japanese input and interrupted drafts

[Try the blind comparisons](http://127.0.0.1:48731/407/Review). Open Replay tests and choose Close mid-composition. Full screen keeps live edits. New tab starts clean. Submit saves votes locally.

## Findings

All eight builds avoided early Send while composing. After explicit Send, one message containing the committed text appeared and survived reload in every build. Both written notes were unchanged across all sixteen trials.

After closing during composition, all four assisted apps restored just the committed prefix. Three controls reopened with the provisional Japanese text appended as ordinary draft text. One control returned an empty composer. No reopened tab showed an unexpected send.

## Limits

The committed prefix was “Gem 58 ”. Provisional しんちゅう was converted to 真鍮. Trusted composition start and keydown with isComposing were observed. The Chromium input API also inserted a newline during Enter in every build, and the commit used an explicit insertText call. No claim about native OS candidate selection, newline handling, exact trailing whitespace or every input method follows. The final comparison ignores edge whitespace. Closing a tab can involve focus changes. Recovery describes the reopened result, without inferring precisely when storage changed.

This reuses study 404 and frozen 2.18.4 with automatic activation. Two repetitions per condition per model across GPT-6.3 Astra and GPT-6.2 Sol. No new generations or design votes counted. See protocol.md, results.csv and captures. Run trials.py, audit.py, prepare.py and gallery_build.py in an empty copy beside studies 404 and 406 using offline Playwright and Pillow with Edge and Python UTF-8.

## Review QA

At 390 and 1280 px, 144 replay image, caption and fit checks passed. All eight live frames entered and exited fullscreen and all eight independent tabs supported Send. Disposable ballot tests passed partial submission, update, persistence, flags, failure, retry and a fresh ballot. See revision-checks.json, allFull.json and tabChecks.json.
