# Does a quick close lose the final edit?

[Plain vs 2.18.15](http://127.0.0.1:48731/451/Review) and [2.18.14 vs 2.18.15](http://127.0.0.1:48731/451/Revision). Choose Replay tests to see the original browser evidence. Each sequence shows the first edit, then two reopenings. There is deliberately no screenshot between the final input and close request.

See protocol.md. 84 fresh Edge trials on unchanged Sunyard outputs, 42 paired comparisons. Two repetitions per field per available app. Each pair uses matched content and opposite timing. The run order reverses on the second repetition. The browser input listener recorded the trusted final edit with the expected text. Timing is measured from when the automation input call returned, without a promise of zero wall time since the actual keystroke. The immediate trials requested close without a programmed wait.

All 22 proposal pairs preserved the final edit on both visits under both timings. Of 20 chat pairs, 16 succeeded under both timings and four under neither. The failures are two plain Sol outputs, repeated twice. One other plain output had no accessible chat panel, and one prior build did not start. No delayed-only recovery. In this sample, waiting longer did not fix missing persistence. No inference about power loss, process crashes, long browser sessions or uncommitted input method text.

close_trial.py collects, evidence.py grades and writes metrics.csv. comparison.py creates the blind galleries once. steps.py checked desktop fullscreen state, new tabs, and replays at 390 and 1280 across both galleries. ballot_test.py used temporary submission storage. verify.py checked 32 side/pair/width combinations and 348 embedded pictures across the two galleries.
