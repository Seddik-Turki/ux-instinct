# Window resize during a drag

[Plain vs 2.18.15](http://127.0.0.1:48731/450/Review) and [2.18.14 vs 2.18.15](http://127.0.0.1:48731/450/Revision). Select Replay tests, then Drag · Resize and Move one pixel. Compare the same step in Drag · Same width. Each side also has Full screen and New tab.

A new follow-up on unchanged Sunyard apps from 442. 11 runnable originals, one startup failure retained in Revision. Two fresh Edge contexts per runnable app. Using the first calibrated grip, drag at 1280 × 860, keep holding, optionally narrow to 1040 × 860, move one pixel in the same direction, reverse six pixels, press Escape, move again and release. Close and open another tab. metrics.py checks event order and movement, exact initial and dragged angles across conditions, and screenshot hashes. A jump means a change greater than three degrees at hold or one pixel, excluding a stable reset to the starting angle. Clean recovery requires both original angles at Escape, after the late release and after reopening.

All 11 paired trials matched before resizing. The two plain Sol outputs showed jumps of 18° and 8° with resize and 0° with fixed width. Both plain Astra outputs stayed within the threshold. No assisted output jumped in either condition. All seven running assisted outputs restored the starting angles throughout cancellation, versus zero of four plain outputs. All 11 responded to reverse movement and left the other panel unchanged. One candidate reached a 0° stop during the initial move, which can hide a jump in one direction.

This is a single additional test per condition per original build. It does not isolate a single phrase, establish pointer accuracy in general or constitute new model generations. The angle readouts are the measurement. No assessment of visual preference is inferred.

resize.py captures, metrics.py builds resize/metrics.csv, comparison.py builds both galleries once. steps.py with and without Revision checked 32 combinations of side, width and pair, including replay bytes and captions. Desktop checks include fullscreen state retention and fresh new tabs. ballot_test.py checked local submissions, updates and retries with temporary storage.
