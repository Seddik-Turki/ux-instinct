# UX Instinct on four web apps

[Open the offline comparison](Compare.html) · [Scores and misses](scores.csv) · [Install](release/INSTALL.md) · [Skill package](UX-Instinct-Cross.zip)

The latest version passed **142 of 144** desktop checks. The design references alone passed **103**. Fourteen pairings improved and two tied. Both ties were chat builds that already passed every check. These are development results on the same four tasks used to tune the skill. A new task or a new generation can behave differently.

| Slice | Design alone | Initial skill | First revision | Desktop revision | Latest |
|---|---:|---:|---:|---:|---:|
| Cart | 18/36 | 21 | 34 | 34 | 34 |
| Messaging | 32/36 | 36 | 36 | 36 | 36 |
| Document | 26/36 | 36 | 36 | 36 | 36 |
| 3D viewer | 27/36 | 36 | 35 | 36 | 36 |
| GPT-6.2 Sol | 51/72 | 65 | 69 | 72 | 72 |
| GPT-6.3 Astra | 52/72 | 64 | 72 | 70 | 70 |
| Frontend Design | 50/72 | 65 | 71 | 70 | 70 |
| Impeccable Harden | 53/72 | 64 | 70 | 72 | 72 |
| All | 103/144 | 129 | 141 | 142 | 142 |

## What changed

- The router initially matched checkout alone for a cart drawer. Adding modal focus and reversible removal made keyboard Undo much more consistent. Capturing state before a click and restoring focus after the render fixed Sol with Harden. Astra with Frontend Design regressed from 9 to 7 on the same revision. Focus stayed outside on open and failed to follow the plus button. Both misses count. The aggregate cart score stayed flat.
- Chat now pairs a composer with feed guidance when the brief mentions reading earlier messages. Two design-only builds used modified Enter to send. They missed the plain Enter convention tested here. The initial skill already scored 36. This sample shows no extra score gain from adding the feed card.
- Editor guidance now preserves a selection through export. All generated editor variants logged an error in the existing dismiss path. ZenPen references an undefined descriptionModal in js/ui.js. The overlay disappears before the exception interrupts cleanup. verify.py reproduces this by clicking the original backdrop. A visible pass does not certify clean state for the next export.
- The viewer rule scopes F to the active surface and reserves typing and modified shortcuts. In one revision a canvas covered the exit control. Moving floating controls outside layout flow fixed desktop. On a narrow viewport, bottom status UI obscured buttons. The last revision added collision checks, a clear upper corner and repositioning after resize or fullscreen changes.

## Separate touch probes

Chrome at 390 × 844 with touch enabled. These are emulated taps on desktop Chrome. [Viewer results](viewer-touch.json) show successful fullscreen entry and exit with rendering intact for 3/4 design-only builds, 1/4 desktop revisions and 4/4 final builds. Each step tested the same four model and reference pairs. [Additional probes](touch.json) use Sol with Frontend Design. Decrementing the last item to zero and tapping Undo went from fail to pass. Long-message delivery and a plain-text download passed in both versions. The earlier viewer probe in that file is repeated in the viewer matrix. Count it once.

## How to interpret the scores

One public codebase per category, run locally. Each model received a short interface description and one complete design text. The task asked for additive JavaScript after initialization. The agent saw no source checkout, test script or expected scores. There were 60 generated scripts, with 16 each for design alone, initial and first revision, eight changed prompts for the desktop revision and four for the final viewer revision. Unchanged prompts reuse the previous output. Original apps are separate reference points. No best-of selection. Low reasoning effort, one draw per changed cell, no human preference testing or statistical significance claim.

The English selector automatically prepended 98–198 estimated tokens per final task using o200k_base. This measures the extra guidance. CLI input totals include much more context. All four briefs triggered without a skill name. This tests deterministic routing on the final request with a design reference present. It cannot estimate native agent discovery. The original 51 topic probes and negative examples run locally.

Nine binary checks per app. Related checks can fail together. The original save button is a fallback for isolating dialog behavior. Cart confirmations are accepted, with Undo scored separately. The IME probe dispatches a composing keydown and checks that the draft remains. It does not simulate an OS input method. The fullscreen check uses browser exit and a center hit test. Focus, key presses, downloads, persistence, WebGL rendering and peer delivery are exercised in Chrome. Screenshots show a single stage and may miss transient issues. Browser exceptions are separate from the scores. The clear next test is a fresh storefront with repeated generations and a second export after cancellation.

[Sources, harness changes and reproduction](REPLAY.md)
