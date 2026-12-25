# UX Instinct · Study 64

Open Start.html first. Reveal the conditions after voting. The design question remains open. No human votes are included.

## Results

| Task | Plain | Portable skill with compact guide | Revised guide |
|---|---:|---:|---:|
| Edit the right occurrence, even after earlier typing | 2/2 | 2/2 | — |
| Undo and redo both the text and the proposal state | 0/2 | 2/2 | — |
| Both competing versions readable after reopening | 0/2 | 2/2 | — |
| Pick the dial before and after separation and resize | 2/2 | 2/2 | 2/2 |
| Fit and reset without losing separation | 2/2 | 2/2 | 2/2 |
| Stop orbit when the window loses focus | 0/2 | 2/2 | 2/2 |
| Focused F toggles native fullscreen in both directions | 0/2 | 2/2 | 2/2 |
| Stay in fullscreen when F repeats | — | 1/2 | 2/2 |
| Ignore composition, key code 229 and already handled F | — | 0/2 | 2/2 |
| Tap a visible control to leave fullscreen | 1/2 | 1/2 | 2/2 |

Each column counts one generation per applicable task from each of gpt-6.1-sol and gpt-6.2-astra. A dash means untested or inapplicable. Blank cells in checks.csv follow the same rule. The two viewport widths are repeated measurements. The history replay reuses a captured state for each editor. It is not another generation. Both plain editors kept separate recipes, but only one competing version was found in each. This measures what readers can recover through the UI.

## Method and limits

The frozen comparison used the same starter and brief for both conditions. No skill call was requested. The guided setup combined the portable 2.15.0 skill with the previous compact project instructions in AGENTS.md. Sol attempted to read the skill but those commands failed. Astra had no observed call. The experiment cannot isolate automatic activation. The follow-up changed the fullscreen paragraph and regenerated both guided viewers. One sample per model cannot separate the effect of wording from generation variability.

Edge ran offline at 390 and 1280 CSS pixels. Native-page tests included rendered red-pixel picking, browser keyboard input and emulated touch. Blur, composition, key code 229 and consumed events were simulated. These are desktop browser tests. A dedicated exit button in one revision exposed a limitation of checking the original button alone. We retested all six viewers by tapping a visible exit or fullscreen button. A separate saved-state replay checked dated buttons missed by the first history probe. The galleries use isolated storage and may encounter browser restrictions on embedded fullscreen.

The optional preview package changes only documentation. To try the same setup, use its portable skill and merge PROJECT-COMPACT.md into a test project's AGENTS.md once. Avoid stacking project guides. The package passed 67 unit tests, 13 routing briefs and four exclusions. These tests do not measure model choice.
