# Limelight · Stage planner

[Version comparison](http://127.0.0.1:48731/181/Revision) · [Blind review](http://127.0.0.1:48731/181/Review)

Development retest. Four new 2.17.37 builds using the unchanged Limelight brief, two per model. Compare with four unaided and four 2.17.35 historical builds from 177, matched by model and run. Automatic inline activation, no quality retries or other design skill. Retain the primary sequence below. Measure reload after a committed keyboard move and after interrupting a subsequent drag separately. Include two-finger ownership. No inference about unseen briefs.

Primary sequence. Select the piano from the list. Hold Right for five keydowns and release. Change view to overhead, select the sofa and tap Right. Undo twice, then redo twice. The first undo should restore the sofa only, the second should restore the piano. Redo should replay both in order. Require distinct movements, no unrelated lamp changes, multiple increments on hold, a working view switch and exact restoration. Repeat without a view switch. Secondary tests cover drag accuracy, cancellation, keyboard focus, title editing, reloading and layout. Record unsupported interactions and harness failures separately.

| Interaction | Without | 2.17.35 | 2.17.37 |
|---|---:|---:|---:|
| Hold moves piano | 4/4 | 4/4 | 4/4 |
| Select sofa and move it alone | 4/4 | 4/4 | 4/4 |
| Undo twice after view click | 0/4 | 4/4 | 4/4 |
| Redo twice after view click | 0/4 | 4/4 | 4/4 |
| Full sequence with changed view | 0/4 | 4/4 | 3/4 |
| Full sequence without view change | 0/4 | 4/4 | 4/4 |
| Piano alone moves under pointer | 4/4 | 4/4 | 4/4 |
| Drag, undo and redo | 0/4 | 4/4 | 4/4 |
| Escape rollback | 2/4 | 4/4 | 4/4 |
| Focus loss rollback | 0/4 | 4/4 | 4/4 |
| Native title selection | 4/4 | 4/4 | 4/4 |
| Title edit and undo | 4/4 | 4/4 | 4/4 |
| Touch cancellation restored | 1/4 | 4/4 | 4/4 |
| Next touch drag commits | 4/4 | 4/4 | 4/4 |
| Touch cycle with undo and redo | 0/4 | 4/4 | 4/4 |
| Secondary finger ignored | 4/4 | 4/4 | 4/4 |
| Owner continues moving | 4/4 | 4/4 | 4/4 |
| Two-finger history cycle | 0/4 | 4/4 | 4/4 |
| Position survives reload | 2/4 | 0/4 | 4/4 |
| Move, undo, redo, cancel drag and reload | 0/4 | 0/4 | 4/4 |

## Review guide

Rate design first. Solo gives one app the panel width. Open Recorded test and choose Cancel and reload to compare the position at Redo with the final step. The recordings come from the original apps. Live panels use simulated storage. Submit saves the vote locally.

## What changed

All four new apps recovered a committed movement and passed the longer recovery sequence. One Astra build used the same ID for an SVG symbol and the Top view button. The selector attaches the click handler to the symbol. The camera did not change, so the primary result is 3/4 even though the keyboard history still works in that build. No generated app was patched.

The median output was 14,575 tokens, compared with 15,664.5 for the older candidate and 12,926.5 unaided. The hint grew from 1,097 to 1,290 characters. Both new Astra runs reported two unsuccessful commands involving the skill. All four runs received the inline cue and produced complete HTML. This tests behavior given automatic inline activation. It does not establish discovery by an unconfigured agent.

## Checks and limits

The desktop and mobile comparisons use original, matched historical builds. Prior files were copied with hash checks. The recovery test reads visible cast rows for one control with a stale announcement. The two-contact probe observes events at the window for a planner that stops propagation before document capture. Superseded probes remain alongside the measurements. The camera check requires a changed canvas image after clicking the requested control.

The new apps had no detected DOM text intersections or page overflow at 390, 600, 900 and 1280 pixels. Canvas lettering was screened with the separate color-mask probe at 390 and 1280 pixels where measurable. One new app had no measurable canvas labels. The older controls include one partly obscured mobile label. These tests cannot score visual preference or rule out every overlap. Edge touch input is simulated. Repeated prompts, four builds per group and historical controls limit inference.

Use the adjacent study directories to reproduce. The archive includes the original HTML, frozen candidate, test scripts and recordings without ballots.

All 32 live movement checks agreed with standalone availability. Both comparison pages passed disposable Submit tests, and 1,280 replay rows matched at phone and desktop widths. Manual review of the four new 390 px opening screenshots found no stacked lettering. ids.py identified the single duplicate ID across 12 original pages.
