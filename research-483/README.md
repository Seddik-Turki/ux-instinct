# Foldline · UX Instinct study 483

[Blind comparison with no skill](http://127.0.0.1:48731/483/Review) · [Blind comparison with 2.18.25](http://127.0.0.1:48731/483/Revision)

Judge the design before using Replay tests. Full screen uses the current preview and keeps edits. Escape returns to the comparison. New tab opens an isolated copy from its initial state. Submit records votes through the local hub. Both galleries reuse the four 2.18.26 builds. Familiarity may influence the second comparison.

## Design

See protocol.md and freeze.json. Same unseen synthetic exhibit workspace prompt for all 12 apps. Two runs each on Astra 6.3 and Sol 6.2 per group. Local automatic routing supplied only the inline guidance. No optional references or extra design skills. All 12 generated apps passed source checks without rerolls. Browser tests use Edge on a desktop. The simulated phone width does not establish touch usability. No visual winner is inferred.

## Results

Each number counts apps out of four. Each held Send path had to pass twice in separate browser contexts.

| Test | No skill | 2.18.25 | 2.18.26 |
|---|---:|---:|---:|
| Idle tab visit, shared draft and durable send | 1 | 4 | 3 |
| Replace draft in second tab, prevent stale send, then send explicitly | 0 | 0 | 4 |
| Both Send paths | 0 | 0 | 3 |
| Ordinary Send produces one message | 4 | 4 | 4 |
| Undo twice and redo only the next draft, then reopen | 0 | 4 | 4 |
| Editor and chat draft recover in both close orders | 0 | 4 | 4 |
| Panel drag and keyboard step individually work | 4 | 4 | 4 |
| Remote keyboard step survives interrupted drag and reopen | 0 | 4 | 4 |
| Median generated tokens | 21,035.5 | 27,384.5 | 27,359 |

When another tab replaced a draft while Send was held, all four plain apps sent the original on release. None displayed the replacement in the first tab before release. One did not carry the initial draft to tab two. Both plain Astra apps lost the sent message on reopening even after an idle visit. All four previous skill builds sent the replacement on release, eight times in eight attempts. All four revised builds kept the replacement and sent it only after a fresh click. One revised Astra build cleared its pending press on window blur and skipped the unchanged send on both attempts despite receiving a trusted click. This conservative cancellation costs one strict pass. The forced interruption reveals possibilities, not prevalence.

All plain apps preserved the initial text selection and supported local replacement, undo and redo. Their failures arose on recovery. For panel motion, all plain apps let the stale drag win over the other tab's arrow adjustment. The two inline messages differ in more than a single phrase. One brief and two generations per model cannot establish broad reliability or model rankings.

## Evidence

From this folder, run inspect_builds.py, metrics.py, press_score.py, audit.py and layout_check.py with Python, Playwright and Pillow. Scores are in scores.csv and metrics.csv. Source files in outputs remain unchanged. The first attempt on one plain Astra Send button used an ID instead of its class. The abandoned captures are in locator-pilot. Test selectors are in selectors.json and grips.json. The 3D grips were chosen manually from desktop screenshots. Replay screenshots come from separate offline browser sessions. Live paired demos emulate storage, while measured interruptions use actual same-origin tabs.

An exploratory long reference test was added after launch. At 390 and 680 CSS pixels every app sent it exactly once without detected document or thread overflow or text intersections in either chat capture. Initial layouts had no page overflow across 36 captures. The line box check flagged one desktop title and eyebrow in the previous version. Their visible letters appear separated. This check cannot judge text drawn inside artwork or aesthetic quality.

Both local pages passed steps.py on both sides of every pair at 390 and 1280 pixels. Desktop checks included native fullscreen, editing continuity and isolation of new tabs. verify.py matched 608 captures per gallery. ballot_test.py tested saving and retry in a disposable database.
