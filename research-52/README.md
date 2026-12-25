# Does a recovery copy contain the missing text?

Open [Compare.html](Compare.html) before reading the rest. Each pair replays a real browser save. Look for Brook 312 and River 873. Open the conflict preview, close it, then reopen the translation. The intervention and baseline run the same design. CSV export has a separate intervention column.

## What went wrong

The first Sol guided translation editor made a local conflict copy, then fell through to the normal save and replaced the primary with the same local text. Its copy had a different ID, but no version of the competing text remained. The intervention skips assignment to the primary in that conflict branch. The saved version remains primary, and the other version is accessible from the existing preview. No generated benchmark file changed.

## Experiment

[experiment.py](experiment.py) compares one app with the change to that same app without it. Each version ran three times in each typing order in fresh Edge contexts. All 12 trials recorded both inputs before the first write. Both edits survived and were readable without changing the primary in 6 of 6 intervention runs and 0 of 6 originals. Every failing original stored identical text and decision state in the primary and the copy. The gallery uses the first run of each order. [check.py](check.py) verified both orders at 390 and 1280 pixels, reopened each primary and tested ballot export.

These measurements isolate a control flow mistake in one implementation. They do not demonstrate that the next skill produces correct code. Further editing of a conflict copy, shared backend writes and user preference were outside this experiment. The controlled change returns the editor to the saved primary. A production app should make that transition clear.

## Reproduce locally

Keep research-51 and research-52 beside one another. In a scratch copy with Playwright and Edge, run `python -X utf8 experiment.py`, then `python -X utf8 check.py`. These replace runs.json and Compare.html in the scratch copy. Timing can vary. The original evidence is in [runs.json](runs.json).
