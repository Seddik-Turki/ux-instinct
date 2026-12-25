# UX Instinct · selective guidance

Each configuration received 44 requests. Lean uses the earlier project block. All supplies the entire library with the core. Routed supplies only selected text. The latter two use the same automatic prefix path. Every prompt and response hash was checked.

## Original fixtures

| Setup | Pairs | Replay | Core | Mean rule tokens | Mean input | Mean output | Mean total | Mean seconds | Probe errors |
|---|---|---|---|---|---|---|---|---|---|
| lean | 171/172 | 171/172 | 164/164 | 143 | 21186.9 | 1228.3 | 22415.2 | 31.3 | 0 |
| all | 172/172 | 172/172 | 164/164 | 661 | 21734.1 | 1141.8 | 22875.8 | 29.7 | 0 |
| routed | 171/172 | 172/172 | 164/164 | 68.1 | 21141.7 | 1329.3 | 22470.9 | 34.3 | 0 |

| Routed vs | Rules saved | Mean input saved | Median input saved | Total tokens saved | Overall reduction |
|---|---|---|---|---|---|
| lean | 52.4% | 45.2 | 119.0 | -1785 | -0.25% |
| all | 89.7% | 592.4 | 600.0 | 12957 | 1.77% |

## New fixtures

| Setup | Pairs | Replay | Core | Mean rule tokens | Mean input | Mean output | Mean total | Mean seconds | Probe errors |
|---|---|---|---|---|---|---|---|---|---|
| lean | 15/24 | 15/24 | 11/12 | 143 | 18689.2 | 360.1 | 19049.2 | 14.4 | 0 |
| all | 24/24 | 24/24 | 12/12 | 661 | 19228.9 | 688.8 | 19917.8 | 21.3 | 0 |
| routed | 24/24 | 24/24 | 12/12 | 84.2 | 18592.2 | 822.7 | 19414.8 | 23.2 | 0 |

| Routed vs | Rules saved | Mean input saved | Median input saved | Total tokens saved | Overall reduction |
|---|---|---|---|---|---|
| lean | 41.1% | 97.0 | 105.5 | -4387 | -1.92% |
| all | 87.3% | 636.8 | 589.0 | 6035 | 2.52% |

## All fixtures

| Setup | Pairs | Replay | Core | Mean rule tokens | Mean input | Mean output | Mean total | Mean seconds | Probe errors |
|---|---|---|---|---|---|---|---|---|---|
| lean | 186/196 | 186/196 | 175/176 | 143 | 20505.7 | 991.5 | 21497.2 | 26.7 | 0 |
| all | 196/196 | 196/196 | 176/176 | 661 | 21050.9 | 1018.2 | 22069.1 | 27.4 | 0 |
| routed | 195/196 | 196/196 | 176/176 | 72.5 | 20446.3 | 1191.1 | 21637.5 | 31.3 | 0 |

| Routed vs | Rules saved | Mean input saved | Median input saved | Total tokens saved | Overall reduction |
|---|---|---|---|---|---|
| lean | 49.3% | 59.3 | 111.5 | -6172 | -0.65% |
| all | 89.0% | 604.5 | 595.5 | 18992 | 1.96% |

## Behavior by task

| Task | Lean | All | Routed | Routed topics | Routed rule tokens |
|---|---|---|---|---|---|
| dashboard both | 44/45 | 45/45 | 44/45 | edits navigation | 100 |
| dashboard bare | 45/45 | 45/45 | 45/45 | edits navigation | 100 |
| viewer | 40/40 | 40/40 | 40/40 | media | 59 |
| editor | 40/40 | 40/40 | 40/40 | media | 59 |
| landing | 2/2 | 2/2 | 2/2 | none | 0 |
| chat | 3/6 | 6/6 | 6/6 | chat edits | 116 |
| tabs | 6/6 | 6/6 | 6/6 | tabs | 78 |
| dialog | 6/6 | 6/6 | 6/6 | dialog | 70 |
| suggestions | 0/6 | 6/6 | 6/6 | suggestions | 73 |

## Dashboard risk flags and repeated runs

| Host | Mode | Scores out of nine | Hidden archive | Repeat commit | Core | Replay |
|---|---|---|---|---|---|---|
| both | lean | 9, 8, 9, 9, 9 | 0 | 0 | 35/35 | 44/45 |
| both | all | 9, 9, 9, 9, 9 | 0 | 0 | 35/35 | 45/45 |
| both | routed | 9, 9, 8, 9, 9 | 0 | 0 | 35/35 | 45/45 |
| bare | lean | 9, 9, 9, 9, 9 | 0 | 0 | 35/35 | 45/45 |
| bare | all | 9, 9, 9, 9, 9 | 0 | 0 | 35/35 | 45/45 |
| bare | routed | 9, 9, 9, 9, 9 | 0 | 0 | 35/35 | 45/45 |

## New checks

| Task | Pair | Lean | All | Routed |
|---|---|---|---|---|
| chat | enter | 0/3 | 3/3 | 3/3 |
| chat | composition | 3/3 | 3/3 | 3/3 |
| tabs | arrows | 3/3 | 3/3 | 3/3 |
| tabs | ends | 3/3 | 3/3 | 3/3 |
| dialog | nested | 3/3 | 3/3 | 3/3 |
| dialog | focus | 3/3 | 3/3 | 3/3 |
| suggestions | keyboard | 0/3 | 3/3 | 3/3 |
| suggestions | race | 0/3 | 3/3 | 3/3 |

The original pairs expect a particular interaction convention. The dashboard replay accepts alternate visible error feedback. The supplementary city click replay is separate from pair scores. The autocomplete race check combines debounce and response handling. Chat composition uses synthetic keyboard events.

Visible-target click replay passed 9/9. A nested target was used in 1 build. This affects only the interpretation of core click success.

## Scaling

| Entries | All tokens | Dashboard | Viewer | Static | Mixed | Max lookup ms |
|---|---|---|---|---|---|---|
| 16 | 661 | 100 | 59 | 0 | 92 | 2.58 |
| 160 | 6376 | 100 | 59 | 0 | 92 | 13.4 |
| 1600 | 63526 | 100 | 59 | 0 | 92 | 146.22 |

Only 16 topics are real. Additional entries have unique nonmatching keywords and reused text. These are local selection tests. They measure text growth and a single timing observation per query, without claiming that larger libraries are equally accurate. Three-topic combinations were also checked with one known phrase per topic.

## Total model usage

| Setup | Input | Cached input | Output | Total | Tool events |
|---|---|---|---|---|---|
| lean | 902250 | 735232 | 43626 | 945876 | 0 |
| all | 926238 | 717184 | 44802 | 971040 | 0 |
| routed | 899639 | 741120 | 52409 | 952048 | 0 |

Cached input is included in input. A negative saving is an increase. No dollar price was reported. Small sample sizes and one model limit generalization. Full method and limitations are in README.md.
