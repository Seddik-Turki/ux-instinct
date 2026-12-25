# Pinwheel · Rotation follow-up

[Review the four revised pairs](http://127.0.0.1:48731/343/Review) · [Original comparison](http://127.0.0.1:48731/341/Review) · [Two repaired viewers](http://127.0.0.1:48731/345/Review) · [Results](audit.csv) · [Candidate](../research-342/README.md)

Open **Replay tests** to compare recorded steps. **Full screen** preserves the current session. **New tab** opens a fresh independent copy. **Link tab** simulates a second workspace on one side. Submit votes saves locally. A/B assignment is randomized. Existing screenshots and the original app outputs remain unchanged. The broken viewers show their actual startup screen in place of unavailable steps.

## Findings
Each column below has four runs, two on GPT-6.3 Astra and two on GPT-6.2 Sol. This follow-up generated four assisted variants using 2.17.84. It reused the exact controls from 341, for twelve unique generations. The initial brief exposed a routing failure before any apps returned. We froze a revised angular cue against the same brief. This is a development study and not an independent replication. The automatic inline hook ran against the unchanged text and the runner supplied its output in assisted calls. No manual UX prompt, design companion, agent tool use or quality retries. This tests routing with inline guidance, not discovery of an installed skill.

| Test | Alone | Initial 2.17.83 | Revised 2.17.84 |
|---|---:|---:|---:|
| 3D startup | 3 | 4 | 3 |
| Continuous 384° sweep with neighbors fixed | 3 | 4 | 3 |
| Escape, late release and reload restored pose | 0 | 0 | 3 |
| Rotation undo and redo | 1 | 0 | 3 |
| Small angular step after resize | 0 | 1 | 3 |
| Brief undo and redo with chat untouched | 0 | 0 | 4 |
| Brief persisted without explicit Save | 3 | 4 | 4 |
| Unsent message persisted after closing | 0 | 4 | 4 |
| Send button delivered once and cleared | 4 | 3 | 4 |
| Enter sent the message | 4 | 4 | 2 |
| Mean output tokens | 13,181 | 15,615 | 20,901 |

The two remaining Enter cases inserted a newline in a multiline editor. The action button worked. One earlier UI shared an ID between an SVG symbol and the send button, leaving the button disabled. Enter still worked. The rotation cue improved recovery without a measurable gain in ordinary 32° rotation. Mean output tokens grew about 59% over controls. There is no evidence here of a visual preference. All four revised builds had clear 320 and 390 pixel layout probes. At desktop width one automated line-box warning concerned two stacked headings with separate visible text.

## What the measurements mean
Three controls and three revised viewers loaded. All working viewers tracked the 32° arc within one degree visually and preserved the other angles. The centerline fit for revised viewers passed within 0.5 CSS px of the measured post. The 384° sweep used 96 four-degree increments. Each displayed angle stayed within 5° of expected travel under the application's sign convention. After narrowing from 1280 to 1120 pixels, the controls changed by 6°, 25° and 32° for a two-pixel pointer step. The revised changes were 0°, 1° and 1°. The descriptive small-step threshold of 3° plus at most 1° additional movement on release was added after observing the raw traces. All these readings concern the top view. The short-window test used 736 by 375 after scrolling into view. One detector picked an overlay swatch. The raw short flag remains false in audit.csv. short_retry.py verified a real drag on the visible leaf changed 211° to 189° and left both other angles intact.

The two WebGL startup failures were caused by mismatched shader uniform precision. Both remain in the denominator. Separate one-line diagnostic repairs restored both, as documented in 345. Repaired gestures do not contribute to this table. 2.17.86 adds a conditional startup reminder and separate Send checks. That candidate has package tests only.

## Reproduction and limitations
Use Python with offline Playwright, Pillow and Edge. Re-run audit.py --live from 341 and 343. It checks frozen inputs, control hashes, source digests, gestures, editor traces, layouts and live gallery records. The browser probes use isolated offline contexts. scout.py captured five widths. rotate.py uses selectors.json and a visible center point per viewer. geometry.py checks projected blue pixels. seam.py, short.py, text_test.py and send_paths.py assess sweep, landscape hit testing, recovery and both send paths. Each send path starts fresh. The brief probe is an unsaved interruption, not an explicit save test. The reports distinguish button sending from Enter. The generated HTML and all native traces are in outputs. Control transfers are tracked by reuse.py.

The opaque gallery sandbox prevents direct editor frame access. adapter.py and fieldbridge.js relay field state for the four assisted previews. Text sizing, composition, focus and history may differ from native behavior. The native scores do not use these preview adapters. For the final iframe build the safety check admits only two reviewed empty about:blank containers. A separate test verified the visible blue leaf where a swatch fooled the image detector. The replay uses native screenshots and captions. Do not pool votes across galleries as independent evidence.
