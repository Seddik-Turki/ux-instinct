# UX Instinct • Round 58

[Open the blind review](Start.html) · [Inspect each check](Results.html) · [Replay saved changes](Conflict.html) · [Compare repaired outputs](Repaired.html)

## What ran

Three synthetic apps each started with one shared visual draft. Sol and Astra each generated two pairs per app. One revision received a general behavior pass and the other received the same prompt plus the checks the local 2.14.0 preview selected automatically. The harness replayed the command. It did not require the model to discover a skill or decide to run a tool. No broader claims about invocation follow from this test. Prompts used a shared art direction for each app. The study did not vary separate design skills. The three briefs deliberately exercise newly reachable topics. See the [plan](protocol.md) for the wording change in Blocking.

The 27 generated HTML outputs include three drafts and 24 unedited revisions. The main review keeps all revisions. Each pair has independent randomized A/B positions saved in the browser. Vote on design before opening the task. Export before moving the file or changing browsers. CSV files contain the key. The reader separates votes made after a reveal. Use synthetic data only.

## Results

| Tests at both widths | General revision | Guided revision |
|---|---:|---:|
| Quire | 4/12 | 12/12 |
| Soundings | 13/20 | 20/20 |
| Blocking | 18/24 | 24/24 |
| Total | 35/56 | 56/56 |
| Restrict to pairs where both apps started | 35/50 | 50/50 |
| Also remove the isolated pointer cancellation test | 33/46 | 46/46 |

These are correlated task checks across twelve pairs with only three layouts. Each check must pass at both 390 and 1280 CSS pixels. The main checks reflect the advice being evaluated. Some are closely related, including returning to results and restoring focus. No single score represents usability or design preference.

- Quire retained concurrent same-phrase changes in four guided outputs and none of the general outputs. Both general Sol outputs had an extra parenthesis confirmed by Node and the browser, so each lost three checks. A separate same-model repair attempt received only the synthetic file and browser error. Each repaired output recovered the two routine persistence checks but still displayed only one competing change. Counting those repairs would bring the general total to 39/56. The saved-state gallery contains the two originally working pairs replayed in both typing orders. The repaired gallery uses a separate ballot.
- Soundings kept drafts, found all three hits and opened the Archive context in both arms. All four guided outputs restored the query and focused hit. Only one general output offered the tested return button and none restored focus through it. Two other hits in the same room confirmed the focus result. A different return method could exist outside the tested controls.
- Blocking stopped after simulated window blur in all four guided revisions and no general revisions. Two general outputs missed an isolated pointercancel event. Browser-emulated touch cancellation also released capture and all eight passed that separate check at both widths. Treat the isolated event as a robustness probe. Device hardware was not tested. A changed rotation input ID initially fooled the test. The rerun located the correct field and both camera checks passed. The original output remained unchanged.

## Design and cost

Guided revisions changed fewer pixels than their controls in all 24 matched screenshot comparisons. Median changed area was 1.07% with checks and 11.12% without, measured against the shared draft. A pixel counted when any RGB channel differed by more than 16. Two broken outputs contribute to this difference. Removing those pairs left 20 of 20 comparisons in the same direction. A more usable mobile layout can change many pixels. No preference votes are included.

Mean input tokens per revision were 22,688 general and 22,946 guided, including the existing file and host overhead. Both averaged 17,472 cached input tokens. Mean output was 4,285 general and 4,798 guided. These values describe the experimental harness.

## Review environment

The galleries isolate each side, simulate local storage and exclusive locks, and omit browser dialogs. Reopen transfers that side's local storage into a new session. Native-state measurements used independent offline Edge contexts with requests intercepted and local synthetic HTML. The comparison kit omits generation scripts, system configuration and account information. No installation is needed. The later preview in the kit includes changes developed after these apps were generated.
