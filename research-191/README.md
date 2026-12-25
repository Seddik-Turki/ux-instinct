# Joinery · Camera-relative movement

[Blind review](http://127.0.0.1:48731/191/Review)

Fresh synthetic brief, frozen 2.17.39, two runs per arm and model. Alternate order by model and run. No prompt tuning, quality retries, extra design skill or UX hints. Supply automatic hook output inline without intervention.

Primary. From the four requested viewpoints, select the blue tool cabinet in the list and move it with the Right arrow, then the Left arrow. Verify observed horizontal movement to the right, return to the same position, no other object movement and actual camera changes. Distinguish missing views, absent keyboard movement and wrong direction. Prefer provided view controls. Check the sign of visible movement by measuring blue pixels on the original canvas. Where identification is uncertain record a measurement limitation. Secondary. Test the up and down axes, keyboard movement history across views, focus loss, interrupted dragging, touch, project title, persistence and fit. Keep visual preference separate.

| Interaction | Without | 2.17.39 |
|---|---:|---:|
| Hold moves cabinet | 4/4 | 4/4 |
| Select workbench and move it alone | 4/4 | 4/4 |
| Undo twice after view click | 0/4 | 4/4 |
| Redo twice after view click | 2/4 | 4/4 |
| Full sequence with changed view | 0/4 | 4/4 |
| Full sequence without view change | 0/4 | 4/4 |
| Cabinet alone moves under pointer | 4/4 | 4/4 |
| Drag, undo and redo | 2/4 | 4/4 |
| Escape rollback | 2/4 | 4/4 |
| Focus loss rollback | 0/4 | 4/4 |
| Native title selection | 4/4 | 4/4 |
| Title edit and undo | 4/4 | 4/4 |
| Touch cancellation restored | 0/4 | 4/4 |
| Next touch drag commits | 4/4 | 4/4 |
| Touch cycle with undo and redo | 0/4 | 4/4 |
| Secondary finger ignored | 4/4 | 4/4 |
| Owner continues moving | 2/4 | 4/4 |
| Two-finger history cycle | 0/4 | 4/4 |
| Position survives reload | 3/4 | 4/4 |
| Reload mid-drag restores committed position | 3/4 | 4/4 |
| Move undo redo and reload mid-drag | 1/4 | 4/4 |
| Orbit then Right and Left | 0/4 | 4/4 |
| front horizontal | 4/4 | 4/4 |
| right horizontal | 0/4 | 4/4 |
| back horizontal | 0/4 | 4/4 |
| left horizontal | 0/4 | 4/4 |
| All four horizontal | 0/4 | 4/4 |
| front vertical | 4/4 | 4/4 |
| right vertical | 0/4 | 4/4 |
| back vertical | 0/4 | 4/4 |
| left vertical | 0/4 | 4/4 |
| All four vertical | 0/4 | 4/4 |
| Tab Enter move undo redo at 1280 | 2/4 | 4/4 |
| Tab Enter move undo redo at 607 | 2/4 | 4/4 |
| Tab Enter move undo redo at 390 | 2/4 | 4/4 |
| No excess document width detected | 3/4 | 4/4 |
| No DOM collision flags | 4/4 | 4/4 |

## How to read the results

Each column counts four generated apps on one synthetic brief. The four viewpoints within one app are repeated measurements. They do not increase the sample size. A fixed world-axis shortcut can be intentional in CAD. The screen-relative criterion here follows the desired behavior for this direct manipulation planner. No design skill was layered on. The generator received the frozen route output in the assisted arm, so this does not estimate discovery by a separate agent runtime.

- Select the cabinet, tap Right four times, then Left four times. Repeat for Up and Down. Use the canvas blue-pixel median, require at least four pixels on the intended dominant axis and a return within four pixels plus exact displayed coordinates. Check that the other two items stay put. The first named camera is the reference. Compare later frames against the previous viewpoint. Treat a small, hidden or clipped cabinet cautiously. The free orbit test uses one off-axis rotation.
- Repeated keydowns before keyup simulate a hold. Test undo twice after changing both the camera and selected object. Separately use Tab, Enter, one Right tap, Undo and Redo with no mouse. The extra reload test refreshes with the pointer still down after a committed keyboard move, undo and redo. Retaining the position and passing the entire sequence are different checks.
- Playwright with Edge and synthetic browser touch input. A responsive viewport does not reproduce every physical device. Check the recorded canvases alongside live panels. Recorded positions are app readouts in metres. Screen displacements are approximate CSS pixels at desktop scale.
- Check DOM text rectangles at rest and after keyboard selection. Sample page width from 320 to 1280 pixels. The canvas probe recolors text in separate instrumented runs to flag covered ink in static views. It skips unstable measurements. These probes cannot judge typography or rule out all collisions.
- Automatic measurements are separate from human preferences. A/B order is randomized by the gallery. The Submit smoke test uses a disposable database. No reviewer votes belong in the benchmark archive.

## Rechecking locally

Use the surrounding UX Instinct workspace for the shared harness, review hub and frozen candidate. Keep the generated HTML unchanged. The results table uses report.py, with costs.py for usage. The camera probes are views.py and orbit.py. Replay evidence is checked by check_sequence.py. New probes added after the original protocol are exploratory. Both Astra controls use six coordinate inputs. Initial observations reading dimensions were discarded and the affected probes repeated. For the first assisted Astra build the position announcement was stale during a drag. The repeated refresh test used the three visible list rows directly and confirmed that a drag preview occurred.

## Findings

All eight builds handled Right in front view. After switching to Back the controls moved left by 22–32 pixels and the assisted builds moved right by 16–32 pixels over four taps. Keep the short screen-direction instruction for direct manipulation. Across all eight, native title editing and undo still worked. A separate keyboard-only path succeeded in both Astra controls but neither Sol control.

The second Astra control raised a width warning at 41 of 57 widths. Its 290 px offscreen drawer extends the document while closed. Horizontal wheel input left the viewport at zero at 390, 607 and 800 px. This is a geometry warning, not confirmed visible breakage. No obvious text-on-text collision stood out in the 32 mobile camera shots. At rest the largest stable masked ink loss was under 2%. Human design preference remains open.

The routed guidance was 1,290 characters. Median output tokens were 13,655 without and 16,295.5 with the skill. This is a small comparison with variable generation lengths. Review QA matched all 640 step rows, 384 image checks and 16 live panels. Submit, revision, persistence and retry passed on a disposable database.
