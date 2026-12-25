# Folio · cabinet studio

[Plain vs automatic](http://127.0.0.1:48731/475/Review) · [Automatic vs optional checks](http://127.0.0.1:48731/475/Revision)

Vote on visual design before reading the results. Full screen A/B keeps the app state. New tab starts a clean separate page. Link tab shares practice data with one side. Use Replay tests for the original browser trials, including both close orders. Submit saves ratings locally. The second gallery reuses the automatic arm. Familiarity with the first gallery may affect preferences.

## Findings

Each column includes two GPT-6.3 Astra builds and two GPT-6.2 Sol builds from one fresh brief, in isolated code-only sessions. No rerolls. No extra design skill or UX checklist in the brief. The builds use 2.18.24. The launcher ran the inline hook locally and supplied the returned context without user invocation. The expanded condition appended three matched paragraphs from the archive. This tests supplied guidance. It does not measure whether an agent voluntarily discovers or reads a file.

| Test | Plain | Automatic | Automatic plus excerpts |
|---|---:|---:|---:|
| Inline and optional context, characters | 0 | 1,449 | 2,856 |
| Click Send once and see one message | 4/4 | 4/4 | 4/4 |
| Send, new draft, Undo twice, Redo and reopen | 0/4 | 4/4 | 3/4 |
| Preserve both edited brief and unsent draft through both close orders and history | 0/4 | 4/4 | 4/4 |
| Arrow changes the angle in the second tab | 4/4 | 4/4 | 4/4 |
| Recover the angle after an interrupted visible drag | 0/3 | 4/4 | 4/4 |
| Full door path including usable drag | 0/4 | 4/4 | 4/4 |
| Median generated output tokens | 20,299.5 | 28,820.5 | 27,251 |

The standard hook was sufficient on this brief. The expanded arm failed one Redo test. These numbers cannot establish that extra guidance hurts, that either model is better or that the visual design improved. Output length increased relative to plain. Votes remain independent and no human preference is inferred.

## What the checks mean

- Writing compares complete text before and after replacing the selected first two characters with x, Undo and Redo. The original tab must retain selection and focus while the other tab edits chat. Close both ways in fresh contexts and reopen both fields. Plain builds lost drafts, plan edits or both. Some plain builds preserved the plan when closed last.
- The primary chat trace inserts each string as one edit. After sending, only the later draft should be recoverable. The supplementary letter-by-letter test was added after seeing an unexpected Redo result. Undo granularity can differ. In the individual-keystroke path, partial reversal alone is not evidence of corruption. One expanded app restored the earlier message twice in the composer, with one actual sent copy. See [the separate repair trial](http://127.0.0.1:48731/476/Review) after blind voting.
- Door tests measure the angle readouts, a stable right door and a visible left-door drag. Tab to the left adjuster in the second tab, press Right, return, move five pixels, release and reopen. Record both visible angles before and after each step. The offline harness sends trusted input to each page separately. The tabs have real visibility transitions. This is a simulated interruption, not a physical device study.
- One plain app fell back from WebGL to a canvas with an incorrect projection. Its visible handle did not move the door. Study 478 tested the offset in an independent copy. No corrections were applied to the benchmark.
- No document-level horizontal overflow or visible text collision flags remained at 390, 680 and 1280 CSS pixels. A false positive came from a collapsed details element. The original raw flags are in survey/. Recheck.py compares the original and corrected scanners on the same fresh page. Geometry does not judge elegance or guarantee legibility.

## Audit

freeze.json signs the plan, prompts, archive and launch sources. inspect_builds.py verifies generation metadata, guidance, no tool traces and hashes. The preview gate allows only two inspected shader attribute declarations named location. Survey.py captures the three opening widths. selectors.json and grips.json map the controls and recorded handle positions. locator-pilot/ holds superseded selectors for a dynamically created chat textarea and a door slider. Offline Playwright uses Edge with local storage and blocked network requests.

Run writing.py, chat.py, typing_test.py, doors.py, preview_check.py, recheck.py and metrics.py after collecting outputs. Scores are in scores.csv. The live previews use a sandbox and simulated storage. The trials use unchanged native app code. comparison.py builds new pages only. steps.py and steps.py Revision test replay at two widths, interactive fullscreen and a clean separate tab on desktop. ballot_test.py uses a temporary database. verify.py compares the embedded apps and each image and caption against its source.
