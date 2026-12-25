# Orbit Hall · Focus in a 3D exhibit planner

[Interactive comparisons](http://127.0.0.1:48731/218/Review) · [Protocol](protocol.md) · [Data](results.csv) · [Usage](usage.csv)

Pick the rover in the inventory and hold Right. While holding it click the capsule. A repeat belongs to the previous movement. Release and press Right again to deliberately move the capsule. Compare the recordings that reverse the release order.

| Outcome | Unaided | 2.17.48 |
|---|---:|---:|
| Right then Left from inventory | 3/4 | 4/4 |
| Right then Left after clicking the capsule | 4/4 | 3/4 |
| Ignore old repeat, accept new press after selection | 0/4 | 4/4 |
| Same with correct Undo and Redo | 0/4 | 4/4 |
| Repeat after dropping another object, history and reload | 0/4 | 4/4 |
| Touch cancellation and subsequent move with history | 1/4 | 4/4 |
| Lost keyup, two movements with separate history | 1/4 | 4/4 |
| Lost keyup, history and reload | 0/4 | 4/4 |
| Screen-relative horizontal movement in all four views | 1/4 | 4/4 |
| Screen-relative vertical movement in all four views | 1/4 | 4/4 |

## Interpretation

Two runs per arm and model, one new brief. Automatic local routing supplied 1,384 characters inline in each assisted run. The exact prompt hashes, version and guidance were frozen before generation. The extended held-arrow guidance activated. This tests hook routing, not unaided discovery. No preference scores are inferred. Different briefs make this an independent application check, not a controlled estimate of the effect of one version change.

Three unaided apps started an inventory movement and allowed the old repeat to move another object. One lacked list movement. All four assisted apps passed the selection test. In the second assisted Sol app arrows with canvas focus orbit the camera. Inventory buttons handle movement. The canvas test required moving the selected exhibit, so it failed. The behavior is a different keyboard mapping, not an unresponsive canvas.

Median uncached model input was 7,466 tokens unaided and 8,605 assisted. Median model output was 14,241.5 and 17,268. Caching and tool use affect these counts. No app was replaced or edited.

## Verification and limits

The harness uses original HTML in isolated Edge contexts. Coordinate readings come from the live inventory. A small focusable frame produces a real blur so the app misses the keyup. Touch cancellation uses browser touch events. Movement direction estimates use selected blue pixels in canvas screenshots. Initial targeting could include navy floors, a purple wall decoration or the blue Orbit control. Initial readings were retained as .navy or .initial. Rechecks excluded the dark background and violet decoration, with inspected pointer targets on two layouts. The gallery safety check accepted strict comparisons against the local drawWall axis variable after inspection. Original code is preserved.

Two builds in each arm had at least one overlay contrast warning across five views. The script samples opaque DOM text over the canvas and skips unstable captures. Visibility and design preference still need human review. Nine apparent collisions in one unaided build were overlapping rectangular bounds of rotated lettering. In all nine captures the two actual glyph masks shared zero pixels. See sign.json. The canvas check cannot cover unmeasured text, other camera poses or every input method.
All 3,184 replay rows matched. The 16 phone and desktop live checks agreed with the original inventory movement response. Submission, edits, persistence and retry were tested using a disposable server.
