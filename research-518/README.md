# Blind design review · 36 generations

1. [First ballot](http://127.0.0.1:48731/518/Review) compares plain and automatically supplied skill guidance.
2. [Revision ballot](http://127.0.0.1:48731/519/Review) compares two skill revisions. One app recurs in both ballots. Submit the first ballot before opening the second to reduce recognition effects.

Each ballot has 12 randomized pairs. Compare Desktop, Phone and Landscape. Select an image for full size and switch with the left and right arrow keys. Use Next design to rate openings first. Try live apps locks the pair's design vote. After interaction shows two recorded states for each side. Full screen keeps the live app state and New tab opens a fresh copy. Return to the review to Submit votes. A new ballot preserves earlier submissions. The page stores practice edits separately from votes. Some apps spend considerable time generating artwork on startup.

## What ran

Plinth, Marquee and Fieldwork each received 12 independent code-only runs. Each of the two requested models supplied two repetitions per condition. Versions differ across studies. Each launcher invoked the frozen local prompt hook and supplied its response only to the two guided conditions. The prompts named no UX behaviors under test and used no extra design skill. Voluntary discovery of optional references was not tested. The gallery assigns presentation sides in the browser and keeps assignments per ballot.

Generation took about 145 minutes. The original paid authorization covered 36 runs. All 36 produced valid HTML with 36 attempts and no generation tool traces. No rerolls. The input and output token totals in audit.log are usage counts and do not establish a dollar cost. The frozen outputs and launch records remain in 509, 515 and 516.

## Evidence and limitations

jobs.py verifies frozen file hashes and per-run identities, hints, prompt digests and output hashes. audit_results.py independently checks pair membership and image presence in both galleries. Each ballot has 72 opening pictures and 48 interaction pictures. The two ballots share one condition, giving 108 distinct opening captures across the three studies. Browser tests used Edge. Preview apps use sandboxed memory storage. Behavior checks ran offline with separate browser contexts and real local storage. Link tab is a simulation.

A preview encoding error was caught during capture. The gallery requires UTF-8 receipts. compat.py recognizes two reviewed local variable declarations and specific empty editor containers so the existing preview checks can distinguish them from navigation and remote embeds. Browser retries changed timeouts and ambiguous room selectors only. A slow app took longer than 16 seconds to initialize. No app source was edited.

[Read the results after voting](RESULTS.md). The report describes behavior and layout observations. No preference votes were inferred or posted by the tests.
