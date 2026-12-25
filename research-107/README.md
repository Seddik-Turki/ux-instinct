# Cuehouse · Shorter version history guidance

[Plain vs short](http://127.0.0.1:48731/107/Review) · [2.17.10 vs short](http://127.0.0.1:48731/107/Revision) · [Long vs short](http://127.0.0.1:48731/107/Original)

Rate design before opening the instructions. Use Reopen after restore to find the newer note beginning with Saffron 681 in version history and the unsent Opal 942 in cast chat. Fresh start lets you try a restore and undo live. Send replays the final state after a two-tab test. Each page has its own ballot. Submit on the local site. Standalone HTML retains browser votes separately. Please finish all comparisons before revealing sides.

## Decision

Keep this as an experiment. Both compact apps offered restore, preserved both versions in full in the history UI after reopening, and supported one-step undo and redo while retaining the draft. Astra exposed an older saved rehearsal rather than the initial live note. Its test restored that saved version. Both models passed offline, concurrent edits, native editing, interrupted composition, room separation, reload and restart probes.

The Sol composer silently adopted the other tab's incoming draft. All six attempts stopped before pressing Send because the two drafts already matched. The keyboard probe stopped too. Astra completed six of six. Both long-form apps had completed all 12 attempts in study 106. These are repeated interactions on one generation per model, not independent generations.

A second test changed the other tab during the press. All eight builds showed a storage event between pointerdown and pointerup. Both compact apps sent the draft present at press and preserved the other revision. Compact Sol still replaced the visible text before release. The resulting transcript alone would have hidden the defect. See intervention.csv and the event traces. The two plain apps each lost one part of the intended result.

## Reproduction and limits

The same synthetic brief was run once with each model through the automatic inline adapter. Historical apps are unchanged. No additional design skill, quality reruns or inferred preferences. See results.csv for six builds and intervention.csv for eight. Earlier preview comparisons use text prefixes. For the two new outputs the full text of both versions was checked. Browser checks used Edge at 1280 and 390 pixels. All 96 gallery panels including previews and skip notices passed. Temporary ballot tests passed on all three pages.

The benchmark used proposed.txt (1,417 characters). One inherited unit test required an explicit reminder about distinct text controls. The candidate restores this sentence and uses the existing version detection with stricter exclusions. The resulting hint is 1,445 characters. The 32 tuning prompts improved from 19 to 32 correct. These cases informed the patch. The packaged version passed 98 unit tests, 334 historical checks, 13 isolated installation prompts and four exclusions. One old exact-output fixture was updated. No length cap was relaxed. The packaged wording has not been benchmarked end to end or installed live. It should not be treated as a fix for the Sol failure.

The scripts use sibling studies, Playwright and Edge. The cue IDs in results.csv refer to the unmodified apps. Standalone comparisons contain the demos. Submission requires the local review hub. This archive excludes real votes.
