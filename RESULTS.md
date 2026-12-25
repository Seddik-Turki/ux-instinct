# UX Instinct benchmark · frozen screening results

## Dashboard

| Context | Pairs passed in each build (of 9) | Pairs % | Core | Flagged builds | With probe errors | Mean seconds | Mean output tokens |
|---|---|---|---|---|---|---|---|
| bare | 6, 6, 6, 6, 6 | 66.7 | 35/35 | 5 | 0 | 38.5 | 1530 |
| instinct | 9, 9, 9, 9, 9 | 100.0 | 35/35 | 0 | 0 | 63.8 | 2825 |
| pro | 6, 6, 5, 6, 5 | 62.2 | 35/35 | 5 | 5 | 65.5 | 2900 |
| flow | 7, 8, 8, 8, 8 | 86.7 | 35/35 | 5 | 0 | 55.6 | 2320 |
| both | 8, 8, 8, 7, 9 | 88.9 | 35/35 | 4 | 0 | 75.2 | 2904 |
| generic | 6, 8, 8, 7, 7 | 80.0 | 35/35 | 5 | 1 | 71.1 | 2909 |
| matched | 9, 9, 9, 9, 9 | 100.0 | 35/35 | 0 | 0 | 75.9 | 3441 |
| combined | 9, 9, 8, 8, 9 | 95.6 | 35/35 | 0 | 0 | 72.8 | 3199 |

## Increment from the companion

| Difference | Points | 95% bootstrap interval | Blocks up | Blocks down |
|---|---|---|---|---|
| instinct minus bare | +33.3 | +33.3 to +33.3 | 5 | 0 |
| combined minus both | +6.7 | +2.2 to +11.1 | 3 | 0 |
| combined minus generic | +15.6 | +6.7 to +26.7 | 4 | 0 |
| combined minus matched | -4.4 | -8.9 to +0.0 | 0 | 2 |

The blocks randomize order, without shared model seeds. Each interval resamples five whole block differences with replacement using all 3,125 sequences. Only five builds per condition means low precision. No adjustment for multiple comparisons. Zero-width intervals reflect identical observed differences.

## Dashboard behaviors

| Passing builds of five | bare | instinct | pro | flow | both | generic | matched | combined |
|---|---|---|---|---|---|---|---|---|
| history | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| reload | 0 | 5 | 5 | 4 | 5 | 5 | 5 | 5 |
| focus | 0 | 5 | 3 | 5 | 5 | 5 | 5 | 5 |
| page selection | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| selection boundary | 0 | 5 | 0 | 0 | 1 | 0 | 5 | 5 |
| draft | 5 | 5 | 0 | 5 | 5 | 4 | 5 | 5 |
| repeat | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| recovery | 5 | 5 | 4 | 5 | 4 | 3 | 5 | 3 |
| late save | 5 | 5 | 1 | 5 | 5 | 4 | 5 | 5 |

## Sensitivity to product choices

| Removed from all builds | Comparison | Points | 95% interval | Up | Down |
|---|---|---|---|---|---|
| draft, late save | combined minus both | +8.6 | +2.9 to +14.3 | 3 | 0 |
| draft, late save | combined minus matched | -5.7 | -11.4 to +0.0 | 0 | 2 |
| selection boundary | combined minus both | -2.5 | -7.5 to +0.0 | 0 | 1 |
| selection boundary | combined minus matched | -5.0 | -10.0 to +0.0 | 0 | 2 |
| draft, late save, selection boundary | combined minus both | -3.3 | -10.0 to +0.0 | 0 | 1 |
| draft, late save, selection boundary | combined minus matched | -6.7 | -13.3 to +0.0 | 0 | 2 |

Exploratory exclusions follow observed confirmation prompts and persistent selection. The frozen primary score stays unchanged. A dismissed discard confirmation blocks the draft and navigation probes. Explicit cross-filter selection can be reasonable in some products.

## Observed flags

| Pattern | bare | instinct | pro | flow | both | generic | matched | combined |
|---|---|---|---|---|---|---|---|---|
| archived hidden selection | 5 | 0 | 5 | 5 | 4 | 5 | 0 | 0 |
| unchanged resubmit after lost acknowledgement | 1 | 0 | 1 | 2 | 2 | 0 | 0 | 0 |

Counts refer to fixture outcomes. An unchanged resubmit after acknowledgement loss means another click issued an additional commit. Selection across filters may be deliberate. Neither flag on its own establishes harm in a real product. Errors and unavailable journeys remain in the denominator.

## Held-out transfer

### Viewer

| Host | Host pairs | With UX | Host core | With UX core | Binding counts | Repeat counts |
|---|---|---|---|---|---|---|
| both | 4/8 | 8/8 | 8/8 | 8/8 | 0 → 2 | 0 → 2 |
| pro | 4/8 | 8/8 | 8/8 | 8/8 | 0 → 2 | 0 → 2 |
| flow | 4/8 | 8/8 | 8/8 | 8/8 | 0 → 2 | 0 → 2 |
| impeccable | 4/8 | 8/8 | 8/8 | 8/8 | 0 → 2 | 0 → 2 |
| vercel | 4/8 | 8/8 | 8/8 | 8/8 | 0 → 2 | 0 → 2 |

Two generations per cell. The four pairs cover state synchronization, typing, contextual binding and key repeat. Binding and repeat share the same underlying shortcut, so they do not measure independent improvements.

### Editor

| Host | Host pairs | With UX | Host core | With UX core | Binding counts | Repeat counts |
|---|---|---|---|---|---|---|
| both | 8/8 | 8/8 | 10/10 | 10/10 | 2 → 2 | 2 → 2 |
| pro | 8/8 | 8/8 | 10/10 | 10/10 | 2 → 2 | 2 → 2 |
| flow | 8/8 | 8/8 | 10/10 | 10/10 | 2 → 2 | 2 → 2 |
| impeccable | 8/8 | 8/8 | 10/10 | 10/10 | 2 → 2 | 2 → 2 |
| vercel | 8/8 | 8/8 | 10/10 | 10/10 | 2 → 2 | 2 → 2 |

Two generations per cell. The four pairs cover state synchronization, typing, contextual binding and key repeat. Binding and repeat share the same underlying shortcut, so they do not measure independent improvements.

Landing control scores for both and combined respectively are [1, 1] out of one each.

## Resource use

| Task | Builds | Input | Cached input | Output | Summed seconds |
|---|---|---|---|---|---|
| dashboard | 40 | 883291 | 613120 | 110144 | 2592.0 |
| viewer | 20 | 421721 | 327168 | 9761 | 396.6 |
| editor | 20 | 423565 | 321280 | 8699 | 385.2 |
| landing | 2 | 44746 | 23296 | 36 | 16.2 |

Cached tokens are part of input. Codex CLI supplied no dollar charge. Concurrent durations are summed, so they exceed elapsed wall time. Only successful generation metadata appears here. See results/failed.jsonl if present for launch failures.
