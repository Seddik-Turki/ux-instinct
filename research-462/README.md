# Beamroom · Stage lighting

[Blind comparison](http://127.0.0.1:48731/462/Review) · [Blind revision comparison](http://127.0.0.1:48731/462/Revision)

Start with the design. Then click the lens, use the wheel and drag a door. Try an arrow immediately after dragging and again after Tab. Enter and the Send button have separate trials. Replay tests opens 62 steps per side. Full screen keeps live state. New tab starts a separate app. Submit records votes on the local computer. No human preferences inferred.

## Study design

One fresh brief, two independent generations apiece from GPT-6.3 Astra and GPT-6.2 Sol per condition, no rerolls. No UX checklist or additional design skill. The local hook supplied the automatic inline guidance for 2.18.18 or 2.18.21 to hosted code-only generations in isolated workspaces. No user invocation. freeze.json fixes the protocol, study code, prompts and route copies. inspect_builds.py verified all 12 output hashes, prompt and hint metadata, models and absence of tool commands. This does not measure whether an agent voluntarily reads optional references. No later package was used.

| Builds out of four | Plain | 2.18.18 | 2.18.21 |
|---|---:|---:|---:|
| Rendered spotlight | 3 | 4 | 4 |
| Zoom on hover | 3 | 1 | 0 |
| Zoom after clicking the lens | 3 | 1 | 4 |
| Escape cancels a door drag through late release and reopen | 0 | 4 | 4 |
| Arrow changes the angle immediately after dragging | 0 | 4 | 4 |
| Held arrow is one reversible edit | 0 | 4 | 4 |
| Tab to a door control, Right then Left | 4 | 4 | 4 |
| Confirmed plan text survives Undo, Redo and reopen without provisional writes | 0 | 3 | 4 |
| Same test in chat | 0 | 3 | 4 |
| Recover first draft after closing | 2 | 4 | 4 |
| Click Send successfully with visible message | 3 | 4 | 4 |
| Send then keep just the next draft through Undo twice, Redo and reopen | 1 | 3 | 4 |
| Enter sends once | 4 | 3 | 4 |
| Shift+Enter inserts a line | 2 | 4 | 4 |
| Median generated tokens | 21,728.5 | 27,827 | 29,230.5 |

All three plain builds with working 3D zoomed. The fourth failed rendering. The strongest evidence for a change in camera behavior is the contrast with the prior version and the focus distinction. A single repeated brief cannot establish a general effect or isolate a phrase. Shift+Enter sent immediately in both single-line plain chats. Two multiline plain chats supported line breaks. The draft test retyped the same marker when no draft reopened. AfterSend therefore measures the later history boundary separately from first-draft recovery.

## Evidence and limitations

- scores.csv is derived by score.py. visual_check.json records scale change from paired stationary, zoom and reverse images in views. The primary score also requires unchanged angles and page scroll. Holding focus and browser modifiers are separate questions. Use study 466 for the latter.
- The plain build without a working renderer showed a WebGL error. We retained its inactive viewport captures and counted 3D failures. The independent slider worked. Study 469 demonstrates a shader correction on a separate copy.
- An unassisted SVG symbol and Send button shared an ID. The actual button stayed disabled while Enter worked. A prior-version build raised a null history-group exception on first typing. Its completed traces remain in .issue files with errors preserved. Only the recorded exception is accepted for replay. The effects remain visible in the scores. App errors from gallery testing are kept separately from gallery errors.
- Survey covered 390, 680 and 1280 CSS pixels. One prior build had overlapping heading line boxes at all widths. The automated geometry flag alone cannot prove overlapping glyphs. No preference scores are implied.
- The preview gate allowed one reviewed empty chat frame and two local attribute-location assignments. harness contains superseded selector errors. Corrected selectors target real controls in the same builds. No generated sources were repaired or replaced.
- steps.py checked fullscreen state and independent tabs at desktop width and all replays at phone and desktop sizes. verify.py matched 496 images and captions per gallery. ballot_test.py exercised submission, edits, failure, retry and persistence in temporary storage.
- The [scroll and modifier trials](http://127.0.0.1:48731/466/Review), [drag correction](http://127.0.0.1:48731/467/Review) and [renderer diagnostic](http://127.0.0.1:48731/469/Review) are supplemental. They leave these scores unchanged.
