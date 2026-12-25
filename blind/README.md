# UX Instinct blind benchmark

[Inspect each build](Report.html) · [Frozen release](frozen.zip) · [Locked protocol](protocol.md) · [Replay guide](REPLAY.md) · [Raw scores](builds.csv) · [Separate follow-up probes](EXPLORATORY.md)

**The skill showed no measurable advantage on these tasks.** The design-only baseline passed every planned check. Adding UX Instinct did the same. These scores cannot distinguish the two conditions or establish that either will be flawless elsewhere.

## Primary result

| Measure | Design guidance alone | With frozen UX Instinct |
|---|---:|---:|
| First generation | 128/128 | 128/128 |
| Second generation | 128/128 | 128/128 |
| Third generation | 128/128 | 128/128 |
| All checks | 384/384 | 384/384 |
| Builds passing all eight checks | 48/48 | 48/48 |
| App, model and design combinations passing all three times | 16/16 | 16/16 |
| Mean within-combination score range | 0/8 | 0/8 |
| Worst build | 8/8 | 8/8 |

There were 48 paired ties, zero wins and zero losses. Each model and each design excerpt scored 192/192 per condition. No browser exceptions were recorded. Replaying every generated script in a new context changed zero of 768 individual judgments. That measures scorer consistency on this machine. Each pairing still has only three fresh generations. The 96 generated scripts have 96 different SHA-256 digests.

## What the tasks measured

| App | Original app | Alone | With skill | Selected card | Extra tokens |
|---|---:|---:|---:|---|---:|
| Expense tracker | 4/8 | 96/96 | 96/96 | Undo | 79 |
| Sign-up validation | 3/8 | 96/96 | 96/96 | Validation | 63 |
| Sortable list | 2/8 | 96/96 | 96/96 | Sortable | 63 |
| Video player | 4/8 | 96/96 | 96/96 | Video | 62 |

Original-app controls had no generated enhancements. They show that the harness detects missing behavior. Differences between the original app and the enhanced app cannot be attributed to the skill. The baseline also received a model-generated enhancement. Extra guidance is estimated with o200k_base.

## How to use the result

The experiment used GPT-6.2 Astra and GPT-6.1 Sol with pinned excerpts from UI UX Pro Max and Vercel Web Interface Guidelines. Each brief described an interaction problem with an existing DOM contract. The terse guidance selected automatically for all four tasks. Native skill discovery was outside the test. The apps were new to this study but came from one public tutorial collection. The models may already know them. All tasks asked for a specific interaction improvement, and each reference already included UX guidance.

The experimenter knew the skill when writing the tests. Model prompts excluded scoring criteria and past results. The scorer read opaque build IDs and scripts independently of condition labels. The assignments were joined after all 96 browser scores and 96 replays were written. The protocol and package were locked before generation. The scorer was finalized against unmodified apps before grading. No script was regenerated to improve a score.

The earlier cross-app study tuned the skill on its own tests. Changing the apps, models and design references together prevents isolating the reason the earlier gap disappeared here. A more discriminating next study would give agents broad feature requests with no named interaction fix, in unfamiliar multi-screen codebases. It should keep the same model and design arms and lock cross-screen recovery checks in advance.

The [results archive](Blind-results.zip) includes the frozen package, reports, score files, manifests and harness. Generated JavaScript remains in the local runs directory. The external project checkouts, reference texts and media stay outside the archive.
