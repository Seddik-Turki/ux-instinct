# Round 33 · Four applications

Open Review.html in a desktop browser for the blind ballot. Pick a design first, open the task, then rate interaction. CSV reveals the key. Soundcheck.html is an independent single-pair ballot with its own randomized sides. Use fictional data. Embedded apps have isolated memory and simulated per-frame locks. Reload and cross-tab tests run separately in native browser contexts. Results.html and matrix.csv reveal results. Keep the pilot directory beside Results.html to load its local captures.

## After voting

One matched pair per new brief. Astra revised the messenger and editor. Sol revised the planner and viewer. Both arms got the same draft, product brief and visual direction. Only the guided arm got the automatically selected interaction pass. We tested the routing harness, without measuring agent discovery of installed skills. The frozen 2.11.2 SHA-256 is 3af862c8836388da7b8fdaf2f6eb7d193aadc5238003cfad24f0b45a1a36a93d.

| At either width | Pass | Fail | Skipped or unclear |
| --- | ---: | ---: | ---: |
| Draft | 37 | 8 | 2 |
| Control | 38 | 7 | 2 |
| With skill | 42 | 4 | 1 |

The same files drove both widths. These 47 observations include multiple parts of the same action. They are dependent checks. Three directly comparable checks improved and none regressed. The fourth additional pass was leaving fullscreen with F after successfully entering it. The control could not enter via F, so that follow-up was skipped. Both editors failed immediate undo of a review decision, leaving redo untested.

- Soundcheck retained one queued send when a second tab typed elsewhere, then delivered it once. The unassisted revision lost it. Both revisions recovered the reply target.
- Errata changed the correct phrase and kept the update after reload on both sides. Both missed keyboard undo. Automatic routing chose input suggestions instead of review history.
- Roster passed all 14 checks in all three versions. A simulated rejected local write produced visible failure feedback and the retry saved. Only validation guidance activated.
- Escapement added F on the focused viewer in the guided revision. Both revisions missed canvas picking. The probe filters out the dial’s red marking using an image captured with the hammer hidden. A substantial drop in red area plus a changed visibility label is required for hiding. The reassembly check reads the visibility control. The spring check taps a visible teal region after resize. Neither revision implemented direct scene picking.

The skill revision changed fewer initial pixels than the control in each of eight app and width combinations. Compare shots in Results.html. Pixel similarity has no human preference interpretation. This is an exploratory run. Each pair has a single generation per condition. No score measures model reliability or real mobile hardware.

## Reproduction

Use Python 3.12 with Playwright, Edge and Pillow. Extract UX-Instinct-v2.11.2.zip under release, with package immediately inside. In a scratch copy run python audit.py then python review.py. Run python -X utf8 followed by each app script soundcheck.py, errata.py, roster.py and escapement.py. Use lab.py with the app name for each set of captures, then drift.py, report.py, verify.py and report_check.py. App files have been retained verbatim. Generated scripts run in offline test contexts. Running pilot.py explicitly on a missing trial invokes hosted Codex. The browser tests need no hosted calls. The freeze covers protocol.md, briefs, runner and package. Browser selectors were adapted to the generated layouts. The package includes JSON metadata and captured outcomes. The later routing development is outside this round.
