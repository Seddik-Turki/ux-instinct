# UX Instinct · Round 51

Open [Review.html](Review.html) first. Vote on visual preference, open the task, and try it on both sides before voting on interaction. Single-side mode gives each app more room. Reopen simulates a tab closing and starting again. Use fictional text.

[Conflict.html](Conflict.html) starts from actual local storage captured after competing edits to one translation. Each pair occurs twice, with a different typing order. The view simulates storage per side. It cannot recreate the original concurrency. Preview both texts, reopen and check whether the original changed.

Export before revealing. After voting, [Ballots.html](Ballots.html) reads exported CSV files locally with their original names. Reimporting a study replaces the previous copy. [Results.html](Results.html) shows measured tasks and screenshot comparisons. The results identify the study arms.

## Complete comparison set

The plan includes three shared drafts and 12 pairs. Each app runs twice on each of two models, with identical visual direction between arms. All 12 pairs passed integrity checks. Both saved-state galleries include eight comparisons each. Choices are stored by trial ID within each gallery when browser storage is available.

See [protocol.md](protocol.md) for primary tasks and [findings.md](findings.md) for caveats. No hosted prompts include ballots, user data, previous research results or evaluation tasks. No skill was installed globally.

## Offline checks

With Python, Playwright, Edge and Pillow, use review.py to rebuild the blind gallery, refresh.py to build the report and recovery pairs, then verify.py, reopen.py, report_check.py, saved_check.py and ballot_check.py to exercise the pages. These checks use isolated browser profiles. The hosted generator is independent of review and verification. Keep original trial files unchanged.

[Start.html](Start.html) links the galleries. Try [Messages.html](Messages.html) for cross-tab send and draft persistence. Each snapshot comes from a fresh run using the same task and records whether it reproduced the first observation. The [additional measurements](Insights.html) are best opened after voting.

For a complete local archive run archive.py after all primary and additional captures exist. kit.py produces the smaller review-only ZIP. Run these in a copy to preserve earlier evidence.
