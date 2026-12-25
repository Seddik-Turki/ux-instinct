# Foley interaction experiments

[Compare the three cases](http://127.0.0.1:48731/230/Review)

Each pair begins with a generated control from study 226. These hand edits are excluded from the blind generation benchmark.

1. Click Send offline and immediately type another sentence. The original cleared the text and left the composer without focus. Restoring focus synchronously after rendering chat changed the full immediate handoff result from 0/2 to 2/2. Two deliberate repeats still worked.
2. Type a draft and use Reopen. The original kept drafts in memory. Storing the current project's draft locally changed both the immediate handoff and repeated-send recovery from 0/2 to 2/2. This simple experiment does not address cross-tab conflict resolution, storage failure or account changes.
3. Open a sound brief. The original inline script could not parse. Parenthesizing the square inside the waveform equation restored startup. The generated original remains unchanged in the benchmark.

repair.py alternates the first two tests in Edge. compare.py adds the syntax diagnostic and builds the gallery. live.py verified twelve checks at 390 and 1280 pixels. ballot_test.py verified partial votes, edits, persistence and retry on a disposable server.
