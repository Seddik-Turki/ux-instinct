# Blind design study · UX Instinct 2.18.40

[Open the eight pairs](http://127.0.0.1:48731/530/Review) · [Protocol](protocol.md) · [Directed findings after voting](RESULTS.md)

The authorized batch completed with 16 valid generated apps and 48 verified captures. Use Submit in the local gallery. The original 2.18.37 pilot was left unstarted. Do not rerun generation.

The first screenshot watcher loaded a different module of the same name. watch.py now imports the local measurement module before loading the renderer. The single affected screenshot was captured again from the original output. Both the live desktop and phone checks passed on all eight pairs. One new-tab attempt timed out in the first pass. retry_live.py allowed time for full-screen exit and refocused the parent between trials. Both sides then passed full screen and standalone tab checks in each desktop pair. The isolated QA used no live votes. The earlier fixture tests cover saved submissions.

## Original preparation notes
# Proposed blind comparison · UX Instinct 2.18.40

The [protocol](protocol.md) and 16 input digests are frozen. This is an alternative to the unstarted 2.18.37 pilot. The proposed experiment uses one batch only. No generation, payment, submission to the live hub or human preference is implied by the rehearsal. No generated gallery exists yet.

Both versions share eight control prompts, identical by digest, the same two apps, Sol 6.2 and Astra 6.3, and two repetitions. All eight guided inputs received the new automatic check. The prompts were used to test activation. They are fresh generation tasks with known routing. No additional design skill is present.

## Checks

- run.py without options verified all 16 request digests twice with local placeholders and no duplicate calls. The study cannot run over results from the earlier pilot.
- check.py verified matched jobs and original control digests. On a white background the test distinguished 16 px #767676 from #777777 and returned missing for the excluded opacity example. Gallery screenshots are recorded before measurement in disposable pages.
- qa.py used old practice apps on temporary servers and a separate database at 1280 and 390 px. It checked the hint sequence, saving, reload, masked export and legacy error handling. The generated applications still need their own verification after generation.
- prepare.py refuses to publish missing pairs. The new gallery uses round 530. The existing [blind review](http://127.0.0.1:48731/518/Review) and [revision review](http://127.0.0.1:48731/519/Review) remain available.
- summarize.py is intended for use after voting. test_summary.py verified pairwise comparisons, ties, unknown measurements and refusal of incomplete groups on fixtures. Interpret the diagnostic alongside the human preferences and task results. No automated contrast result is a design vote.

Manifest SHA-256 202d7609c74d394a9cf8bb93ead412acad429b27e660589227d4c290613014f2

Analysis script SHA-256 511387a594ca07d37732146d4b70268ff07a651375610636610059c5128aa31c

