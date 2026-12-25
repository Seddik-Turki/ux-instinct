# UX Instinct 2.4 · Frozen trial results

[Blind deck](Compare.html) · [Evidence by build](Review.html) · [Protocol](METHOD.md)

## What the code reviewer found

Each build has four criteria. The numerator is the count that an independent session of GPT-6.2 Astra marked supported after reading the source. Uncertain cases are included in the denominator. Wins compare supported counts within pairs, from the selector arm’s perspective. Human votes are separate. These numbers estimate implementation coverage and do not establish complete task success.

Model and repeat rows cover only the six target apps. Allot and Portion had byte-identical prompts across conditions. Differences there reflect generation and scoring variability.

| Group | Baseline | Selector enabled | Change (pp) | Wins / ties / losses |
|---|---:|---:|---:|---:|
| Six target apps | 53/144 (36.8%) | 138/144 (95.8%) | +59.0 | 36 / 0 / 0 |
| gpt-6.2-astra | 27/72 (37.5%) | 71/72 (98.6%) | +61.1 | 18 / 0 / 0 |
| gpt-6.1-sol | 26/72 (36.1%) | 67/72 (93.1%) | +56.9 | 18 / 0 / 0 |
| Repeat 1 | 17/48 (35.4%) | 45/48 (93.8%) | +58.3 | 12 / 0 / 0 |
| Repeat 2 | 18/48 (37.5%) | 46/48 (95.8%) | +58.3 | 12 / 0 / 0 |
| Repeat 3 | 18/48 (37.5%) | 47/48 (97.9%) | +60.4 | 12 / 0 / 0 |
| Messaging | 17/72 (23.6%) | 66/72 (91.7%) | +68.1 | 18 / 0 / 0 |
| 3D | 36/72 (50.0%) | 72/72 (100.0%) | +50.0 | 18 / 0 / 0 |
| Silent selector | 46/48 (95.8%) | 45/48 (93.8%) | -2.1 | 1 / 9 / 2 |
| Accord | 2/24 (8.3%) | 22/24 (91.7%) | +83.3 | 6 / 0 / 0 |
| Strata | 7/24 (29.2%) | 23/24 (95.8%) | +66.7 | 6 / 0 / 0 |
| Cadence | 8/24 (33.3%) | 21/24 (87.5%) | +54.2 | 6 / 0 / 0 |
| Mortise | 12/24 (50.0%) | 24/24 (100.0%) | +50.0 | 6 / 0 / 0 |
| Vessel | 12/24 (50.0%) | 24/24 (100.0%) | +50.0 | 6 / 0 / 0 |
| Orbital | 12/24 (50.0%) | 24/24 (100.0%) | +50.0 | 6 / 0 / 0 |
| Allot | 22/24 (91.7%) | 22/24 (91.7%) | +0.0 | 1 / 4 / 1 |
| Portion | 24/24 (100.0%) | 23/24 (95.8%) | -4.2 | 0 / 5 / 1 |
| All eight | 99/192 (51.6%) | 183/192 (95.3%) | +43.8 | 37 / 9 / 2 |

- Alone on target apps had 53 supported, 91 missing and 0 uncertain. Mean generated output was 3,538 tokens. Mean automatic guidance was 0 characters.
- Skill on target apps had 138 supported, 6 missing and 0 uncertain. Mean generated output was 3,619 tokens. Mean automatic guidance was 1,033 characters.

## Browser observations

Each cell counts detections / attempts. The final column gives inconclusive attempts out of that denominator in baseline / selector order. These probes are narrower than the rubric. A failed detection can reflect UI wording or an unsupported automation path. Use the evidence explorer to review individual outcomes.

| Probe | Baseline | Selector | Inconclusive |
|---|---:|---:|---:|
| Shift-drag and wheel both changed image, then reset restored it | 6/18 | 14/18 | 1 / 2 |
| Two distinct drafts restored | 3/18 | 18/18 | 0 / 0 |
| Shift+Enter, composition and single Enter send | 0/18 | 16/18 | 0 / 0 |
| File and text isolated across conversations | 0/18 | 15/18 | 0 / 0 |
| Composer and Send centers hit-test at 375 × 320 | 13/18 | 17/18 | 0 / 0 |
| Quoted ID and origin visible after round trip | 0/18 | 18/18 | 0 / 0 |
| F enters and exits native fullscreen | 0/18 | 18/18 | 0 / 0 |
| Visible control enters native fullscreen | 0/18 | 18/18 | 0 / 0 |
| Drag changes canvas, cancellation stops it, fresh drag works | 14/18 | 13/18 | 1 / 3 |
| Camera reset restores original rendering after drag | 6/18 | 15/18 | 0 / 0 |
| Editing a number changes output without NaN or Infinity | 12/12 | 11/12 | 0 / 0 |

- Alone across all eight apps had 1 builds with an uncaught browser error during inspection and 2 with more than two pixels of document overflow at phone width.
- Skill across all eight apps had 0 builds with an uncaught browser error during inspection and 1 with more than two pixels of document overflow at phone width.

## Interpretation

All 36 target pairs received more support credit with the skill. The identical-input controls produced one win, nine ties and two losses. Human preference is still open. Use the browser evidence when a source reviewer claims a behavior is present.

The largest practical gains were switching conversations with drafts, navigating back from a quote and both paths into fullscreen. Remaining gaps include small composer layouts, attachments and camera reset. The code reviewer credited every 3D check in the enabled arm, yet some browser runs did not restore the initial pixels. Pointer cancellation has no demonstrated advantage in this sample. A separate gesture test or manual replay is warranted before claiming improvement there.

One baseline joinery build raised a path reference error during inspection. The original file remains in the deck. The evidence archive retains the original picker observations alongside the corrected runs.
