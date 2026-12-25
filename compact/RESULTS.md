# Automatic guidance and context cost

## Mean tokens per build

| Mode | Rule text | Input | Added input | Overhead saved | Output | Input + output | Cached input | Seconds |
|---|---|---|---|---|---|---|---|---|
| none | 0 | 21073.4 | 0.0 | — | 1093.4 | 22166.8 | 15496 | 30.7 |
| full | 939 | 22056.2 | 982.8 | 0.0% | 1196.3 | 23252.5 | 11284 | 33.1 |
| lean | 143 | 21275.8 | 202.4 | 79.4% | 1216.4 | 22492.2 | 15328 | 33.2 |
| micro | 80 | 21168.5 | 95.1 | 90.3% | 1389.0 | 22557.5 | 15696 | 35.8 |

Rule text uses o200k_base on normalized newlines. Added input subtracts the no-guidance mean over the same 32 requests. Full includes the installed skill. The short variants contain the automatic block alone. Cached input is a subset of input. Overall means reflect the task mix, including 20 media and editor runs per mode. No monetary cost was provided.

## Matched requests

| Mode | Median added input | Median overhead saved | Median input saved vs full | Mean input saved vs full | Total saved vs full |
|---|---|---|---|---|---|
| full | 1026.0 | 0.0% | 0.0 | 0.0 | 0.00% |
| lean | 180.5 | 82.4% | 846.0 | 780.4 | 3.27% |
| micro | 117.5 | 88.5% | 909.0 | 887.8 | 2.99% |

Pairs match task, host and randomized block. Median overhead saved compares medians of paired deltas against no guidance. Total savings include outputs. A negative saving means a larger request. These additional cost summaries were chosen after seeing large between-session fluctuations. They do not change behavioral grading.

## What stayed working

Micro · Below full on editor passed, editor core.

Lean · No observed drop on the prespecified group checks.

### Dashboard · both

| Mode | Pairs | Replay | Core | Mean input | Mean output | Hidden archives | Repeat flags | Probe errors |
|---|---|---|---|---|---|---|---|---|
| none | 32/45 | 36 | 35/35 | 23351 | 3340 | 4 | 1 | 5 |
| full | 42/45 | 45 | 35/35 | 24661 | 3420 | 0 | 2 | 0 |
| lean | 44/45 | 45 | 35/35 | 23815 | 3251 | 0 | 0 | 0 |
| micro | 43/45 | 45 | 35/35 | 23327 | 3824 | 0 | 1 | 0 |

| Passing builds | none | full | lean | micro |
|---|---|---|---|---|
| history | 5 | 5 | 5 | 5 |
| reload | 5 | 5 | 5 | 5 |
| focus | 5 | 5 | 5 | 5 |
| page selection | 5 | 5 | 5 | 5 |
| selection boundary | 1 | 5 | 5 | 5 |
| draft | 2 | 5 | 5 | 5 |
| repeat | 5 | 5 | 5 | 5 |
| recovery | 1 | 2 | 4 | 3 |
| late save | 3 | 5 | 5 | 5 |

Micro minus full +2.2 points. Descriptive 95% block bootstrap range -4.4 to +8.9.

Lean minus full +4.4 points. Descriptive 95% block bootstrap range -4.4 to +11.1.

### Dashboard · bare

| Mode | Pairs | Replay | Core | Mean input | Mean output | Hidden archives | Repeat flags | Probe errors |
|---|---|---|---|---|---|---|---|---|
| none | 31/45 | 31 | 35/35 | 18950 | 1615 | 5 | 4 | 0 |
| full | 45/45 | 45 | 35/35 | 19839 | 2446 | 0 | 0 | 0 |
| lean | 45/45 | 45 | 35/35 | 19130 | 2170 | 0 | 0 | 0 |
| micro | 45/45 | 45 | 35/35 | 19070 | 2388 | 0 | 0 | 0 |

| Passing builds | none | full | lean | micro |
|---|---|---|---|---|
| history | 5 | 5 | 5 | 5 |
| reload | 0 | 5 | 5 | 5 |
| focus | 1 | 5 | 5 | 5 |
| page selection | 5 | 5 | 5 | 5 |
| selection boundary | 0 | 5 | 5 | 5 |
| draft | 5 | 5 | 5 | 5 |
| repeat | 5 | 5 | 5 | 5 |
| recovery | 5 | 5 | 5 | 5 |
| late save | 5 | 5 | 5 | 5 |

Micro minus full +0.0 points. Descriptive 95% block bootstrap range +0.0 to +0.0.

Lean minus full +0.0 points. Descriptive 95% block bootstrap range +0.0 to +0.0.

### Viewer

| Mode | Pairs | Replay | Core | Mean input | Mean output | Hidden archives | Repeat flags | Probe errors |
|---|---|---|---|---|---|---|---|---|
| none | 20/40 | 20 | 40/40 | 20844 | 516 | 0 | 0 | 0 |
| full | 40/40 | 40 | 40/40 | 21871 | 492 | 0 | 0 | 0 |
| lean | 40/40 | 40 | 40/40 | 21023 | 571 | 0 | 0 | 0 |
| micro | 40/40 | 40 | 40/40 | 21030 | 625 | 0 | 0 | 0 |

| Passing builds | none | full | lean | micro |
|---|---|---|---|---|
| state sync | 10 | 10 | 10 | 10 |
| typing | 10 | 10 | 10 | 10 |
| binding | 0 | 10 | 10 | 10 |
| repeat | 0 | 10 | 10 | 10 |

### Editor

| Mode | Pairs | Replay | Core | Mean input | Mean output | Hidden archives | Repeat flags | Probe errors |
|---|---|---|---|---|---|---|---|---|
| none | 40/40 | 40 | 50/50 | 21006 | 502 | 0 | 0 | 0 |
| full | 40/40 | 40 | 50/50 | 21820 | 399 | 0 | 0 | 0 |
| lean | 40/40 | 40 | 50/50 | 21116 | 608 | 0 | 0 | 0 |
| micro | 38/40 | 38 | 49/50 | 21123 | 710 | 0 | 0 | 0 |

| Passing builds | none | full | lean | micro |
|---|---|---|---|---|
| state sync | 10 | 10 | 10 | 10 |
| typing | 10 | 10 | 10 | 10 |
| binding | 10 | 10 | 10 | 9 |
| repeat | 10 | 10 | 10 | 9 |

### Landing

| Mode | Pairs | Replay | Core | Mean input | Mean output | Hidden archives | Repeat flags | Probe errors |
|---|---|---|---|---|---|---|---|---|
| none | 2/2 | 2 | 4/4 | 22171 | 14 | 0 | 0 | 0 |
| full | 2/2 | 2 | 4/4 | 23197 | 18 | 0 | 0 | 0 |
| lean | 2/2 | 2 | 4/4 | 22352 | 13 | 0 | 0 | 0 |
| micro | 2/2 | 2 | 4/4 | 21936 | 18 | 0 | 0 | 0 |

| Passing builds | none | full | lean | micro |
|---|---|---|---|---|
| static | 2 | 2 | 2 | 2 |

## Total usage for each set of 32 builds

| Mode | Input | Output | Total | Tool events |
|---|---|---|---|---|
| none | 674349 | 34988 | 709337 | 0 |
| full | 705800 | 38281 | 744081 | 0 |
| lean | 680826 | 38926 | 719752 | 0 |
| micro | 677391 | 44449 | 721840 | 0 |

A tie in this small sample cannot establish equivalence. Compare per-behavior counts for tradeoffs masked by totals. The bootstrap resamples whole matched blocks, with all 3,125 sequences and no shared model seeds. See the methods for limitations.
