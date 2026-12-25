# Plinth · Focus, held arrows and interruption

[Interactive comparisons](http://127.0.0.1:48731/213/Review) · [Protocol](protocol.md) · [Results](results.csv) · [Usage](usage.csv)

Select the sculpture by name and press Right and Left. Repeat by clicking the sculpture itself. Then hold Right on the bench, select the sculpture before releasing the key, and watch whether it moves on its own. The first three recordings separate clicking the inventory, focusing the canvas programmatically and clicking the actual geometry.

## Findings

| Task | Without | Frozen 2.17.46 |
|---|---:|---:|
| Inventory click, Right then Left | 3/4 | 2/4 |
| Focus the canvas, Right then Left | 4/4 | 4/4 |
| Click sculpture, Right then Left | 4/4 | 4/4 |
| Hold Right, change selection, ignore repeat and accept fresh press | 0/4 | 0/4 |
| Release before switching and accept subsequent presses | 3/4 | 2/4 |
| Drag with history | 1/4 | 2/4 |
| Blur during drag | 0/4 | 2/4 |
| Touch interruption and recovery | 1/4 | 3/4 |
| Camera-relative horizontal movement across four views | 1/4 | 1/4 |

In the held-key test all five builds supporting list movement transferred the old repeat to the newly selected sculpture. The other three never started the expected movement from the list. Their stillness is not a successful recovery. Camera direction checks require visible displacement measured by blue pixels and a return to the initial coordinates. Missing keyboard movement also fails those checks.

The automatic hook selected gallery, manipulation and media. All four assisted apps got a 574-character fallback about drag recovery. Attempts to load the detailed route failed. The fallback did not include held-arrow behavior. This is an activation failure for the frozen integration. The [routing change](../research-214/README.md) recognizes a physical gallery and positional inventory. It has yet to be tested in fresh generated apps.

## Readability

Across 72 probes at three widths and three states, 63 had measurable 2D canvas text. The sampled text rectangles produced no clipping or overlap flags. The probe only sees the latest measured 2D labels. An attempted move may leave the same layout. The [contact sheet](contact.jpg) is a visual aid.

In the first assisted Sol design, a pale orbit hint crossed the pale floor. The [contrast probe](contrast.json) took stable before, hidden and restored captures in Edge at 1280 pixels. At the default angle 124 of 581 changed pixels had a foreground-to-background estimate below 4.5, with a minimum near 1.03. All four preset views gave a minimum near 9.37. These are sampled ratios for one instruction, not a whole-page accessibility rating. Check overlays against multiple camera backgrounds.

## Method

Two runs per model and arm in a synthetic standalone brief. No preference inferred. The [focus-only gallery](http://127.0.0.1:48731/215/Review) reuses the first Sol pair. Do not count it twice. Original HTML hashes are checked. Early coordinate probes read sizes or found no values where apps used editable fields. The archived .initial observations were replaced for scoring with reads of the actual position inputs. All comparisons use unmodified generated apps in sandboxed previews. Replay data comes from the original runs.
Gallery checks passed for 2,752 recorded table rows and all 16 live inventory responses at 390 and 1280 pixels. Submission, editing, persistence and retry were checked on a disposable review server.
