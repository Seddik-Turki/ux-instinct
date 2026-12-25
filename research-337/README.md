# Flytower · Combined interaction study

[Review the revised pairs](http://127.0.0.1:48731/337/Review) · [Original pairs](http://127.0.0.1:48731/335/Review) · [Measurements](measures.csv) · [Candidate](../research-336/README.md)

Use **Full screen A/B** for the current live state, or **New tab** for a clean independent copy. **Sizes & gestures** switches between captured widths and steps. **Link tab** simulates a shared workspace for one side. Submit votes saves locally. The recorded samples retain their original appearance even when the live app changes.

## Results
Two GPT-6.3 Astra and two GPT-6.2 Sol runs per condition. The revised run reused all four unassisted HTML files byte for byte. Twelve unique apps were generated, with no quality retries. The runner invoked the automatic hook for each assisted run with the frozen brief. It appended the response to the request, so this measures hook routing and behavior in a code-only reply. It does not test agent discovery of an installed skill. The revised run is a development follow-up on the same brief after correcting the output-format false positive.

| Observed behavior | No skill | 2.17.80 | 2.17.81 |
|---|---:|---:|---:|
| Arrow moved only the selected column | 4 | 3 | 4 |
| Undo and redo after keyboard movement | 1 | 0 | 4 |
| Escape restored a moved column | 1 | 1 | 4 |
| Stable after orbit and resize | 0 | 0 | 4 |
| Undo and redo after resized drag | 1 | 0 | 4 |
| Typing and cursor arrows left scenery alone | 4 | 4 | 4 |
| Script returned after close | 4 | 4 | 4 |
| Unsent chat returned after close | 2 | 4 | 4 |
| Next draft returned after offline send and reload | 2 | 4 | 4 |
| Mean generated output tokens | 16,681 | 19,691 | 24,685 |

Controls moved 1.65–2.85 m for a 2 px step after resizing from 1280 to 1120 mid-drag. Revised builds moved 0.041–0.063 m. Both arms had the same prescribed pointer path relative to the column. Stability requires a verified orbit and move, unchanged pose on resize, unchanged pose on release, and travel no more than the larger of 0.15 m or twice the same-size step. This descriptive threshold was set after the first observation. Raw distances are included. Undo and redo were tested with Ctrl+Z and Ctrl+Shift+Z. The recovery check typed distinct markers, closed the page after a short pause and reopened in the same browser context. One editor exposed a title field first, so it tested that editable text. The offline check measures the visible transcript and later draft, not network delivery. No preference is inferred from layout or behavior.

## Verification
Run python audit_fly.py from this directory. The original HTML, frozen briefs, activation text, hashes and per-run browser traces are in 335 and 337. reuse.py verifies the control copies. Browser scripts use offline Playwright with Edge and Pillow. movement.py reads live coordinates and captures native views. recovery.py uses selectors.json. report.py summarizes results. compare.py builds the review. The review server pins the gallery on first use.

Three revised builds directly access nested frame documents. The opaque review sandbox prevents that. adapter.py and fieldbridge.js relay text, selection and keyboard events across the boundary for those previews. Raw outputs and native scores remain unchanged. Preview fidelity for composition, scrolling and multi-tab history is not fully established. The independent tab is still sandboxed and starts fresh. Reload durability is scored in native browser contexts. This sample cannot establish general performance or visual preference. The increased output size deserves further testing.
