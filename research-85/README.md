# Arcade · Study 85

Open Review.html first. Vote on appearance before expanding the interaction task. Try Solo at full width for each side. Reveal after voting and export your ballot. Results.html contains the unblinded initial screenshots and displacement graphs. Change the model and interruption to inspect all eight side-by-side comparisons. No human votes are included.

## What happened

| Test | Plain | Inline |
|---|---:|---:|
| Move just the red counter | 2/2 | 2/2 |
| Orbit, move, reset camera without losing the move | 2/2 | 2/2 |
| Undo and redo one completed move | 0/2 | 2/2 |
| Escape restores position and ends drag | 0/2 | 2/2 |
| Blur restores position and ends drag | 0/2 | 2/2 |
| Pointer cancellation restores and ends drag | 0/2 | 2/2 |
| Capture loss restores and ends drag | 0/2 | 2/2 |
| Previous redo survives a canceled move | Ineligible | 2/2 |

The two plain apps stopped the drag after pointer cancellation and capture loss but kept the preview position. After Escape or blur they continued following the pointer. Neither could undo the first move, so the redo-branch test did not apply. The two guided apps passed all four recovery scenarios. The original brief did not request history or cancellation behavior.

## Measurement

The same brief, two hosted models, one generation per condition per model. No starter or response editing. The 2.16.5 selector chose manipulation and media. An adapter supplied the short fallback without the tool request. See context.txt for the exact text. There was no native hook test. Inline input totaled 37,379 tokens versus 37,209 for plain. Output was 11,784 versus 10,887. Cache conditions differed. No run issued commands.

At 1280 CSS pixels in offline Edge, a mouse moved the red counter. A three-pixel tolerance on rendered color centers accounts for raster variation. A valid preview required at least eight pixels of motion with other objects stable. Capture loss used real browser release. Window blur and pointer cancellation were dispatched events. Camera reset checked that both untouched objects returned within tolerance and the edited object remained displaced. Results use the dedicated Orbit and Move or Arrange buttons. Initial probes using empty floor or assuming the button said Move did not work in all builds. Those probes are retained under motion.turned in measurements.json. Use camera for the final measurement.

The green detector initially missed the muted plinth in the Sol inline app. The affected standalone tests were rerun with a green dominance threshold of 20 instead of 35. Red and blue were unchanged. No app was regenerated. The gallery used the lower green threshold on all four apps. Its tests at 390 and 1280 covered drag isolation, reopening, voting, reveal and CSV export. The graph checks covered each interruption and model at both widths. Narrow width tests used mouse input and do not establish touch support.

These are four samples in one task. A result across several related checks is not independent replication, and visual preference remains unmeasured.
