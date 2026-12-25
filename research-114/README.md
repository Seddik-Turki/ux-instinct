# Bayline 113

Try Review.html before looking at results.csv or the filenames in outputs. Submit requires the local review hub at http://127.0.0.1:48731/114/Review. Each browser assigns its own sides.

Bayline transfer check. The original candidate failed to activate the full arrow guidance on this brief, so this is a development test. Freeze the corrected candidate before generation. Compare automatically injected inline guidance with no skill on the identical brief. Two independent runs per arm for Astra 6.3 and Sol 6.2 at medium reasoning, counterbalanced. No separate design skill or quality retries. Measure list click then Right, Tab then Right without Enter, Ctrl+Z and redo, top view direction, cancellation and recovery after capture loss. Review label spacing separately. Do not pool scores across briefs.


## Results in Edge

| Passed | Without | With |
|---|---:|---:|
| List → Right | 4/4 | 4/4 |
| Tab → Right | 3/4 | 4/4 |
| Tab → Enter → Right | 4/4 | 4/4 |
| Canvas → Right | 4/4 | 4/4 |
| List nudge undo and redo | 0/4 | 4/4 |
| Keep list focus | 4/4 | 4/4 |
| Top ↑ then ↓ | 4/4 | 4/4 |
| Grab cursor | 4/4 | 3/4 |
| Drag | 4/4 | 4/4 |
| Drag undo and redo | 0/4 | 4/4 |
| Escape | 2/4 | 4/4 |
| Capture loss rollback | 0/4 | 4/4 |
| Simulated blur rollback | 0/4 | 4/4 |
| Touch cancel rollback | 0/4 | 4/4 |
| Two release orders with history | 0/4 | 4/4 |
| Native title history | 4/4 | 4/4 |
| Camera independence | 0/4 | 4/4 |
| Room limits | 4/4 | 4/4 |
| Repeated Right moves | 4/4 | 4/4 |
| One undo for a hold | 0/4 | 0/4 |
| Title caret isolation | 4/4 | 4/4 |

## Reading the comparison

The desktop list test selects the blue kiln and taps Right. The keyboard-only test tabs to that row without pressing Enter. Undo and redo must return to the exact displayed coordinates. Top view uses the median blue pixel to check movement. The screen direction follow-up in study 116 measures the camera-relative drift separately.

In 48 initial layout checks (three widths, two views, eight apps), one phone layout places the third item beyond the viewport inside a horizontally scrollable row. All eight shelving cards could be brought into view at 390 pixels and moved independently using Left. No text collision was confirmed in the phone screenshots. This does not cover all zoom levels or scene positions.

One baseline announced selection coordinates before its live equipment list. Even with extra settling time the announcement stayed unchanged during a drag. The corrected parser skips that announcement and reads live X and Z. The primary results use the corrected measurements. The earlier readings are preserved as .announcement* and .settled*.

## Scope

The prompt exposed a topic combination missing in 2.17.15. This study tested the corrected 2.17.16 with local automatic routing and hosted inline injection. The prompt is a development case. Tests for holding an arrow and isolating title selection were added after the original freeze and are exploratory. One hold consisted of keydown, six more keydowns and keyup. A single undo must restore the original coordinates. Replacing the penultimate letter with Shift+Left should leave the equipment position untouched.

The two-finger logger initially shadowed a page drawing function, and one app listed dimensions ahead of X and Z. Affected measurements were repeated using a dedicated logger name and explicit axes. The earlier records remain in the archive. No apps were edited or regenerated for quality. QA ballots used an isolated test database. The study scripts depend on sibling research utilities. The gallery embeds the builds with interruption controls.
