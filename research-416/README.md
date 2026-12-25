# Triptych · edition recovery retest

[Compare no skill with 2.18.7](http://127.0.0.1:48731/416/Review) · [Compare 2.18.6 with 2.18.7](http://127.0.0.1:48731/416/Revision)

Use Full screen A or B to keep the running app and hide the review UI. Esc returns to the ballot. New tab opens a clean independent view. Submit saves locally. For a blind first impression, vote before reading below.

## Scope

Study 414 supplied the eight earlier builds. Four fresh generations used the same prompt, twice per model, with the 2.18.7 candidate and its 1,437-character automatic inline hint. Each new build appears in both galleries. This is a targeted rerun on a known brief. No extra design skill or manual repairs to generated apps. Desktop Edge with local state and simulated connectivity. There are no inferred design votes.

| Outcome in four builds per condition | No skill | 2.18.6 | 2.18.7 |
|---|---:|---:|---:|
| Click cover, tap then hold arrow, Undo in two steps with draft intact | 0 | 4 | 4 |
| Both covers independently draggable | 4 | 4 | 4 |
| Escape and tab switch cancel a drag through reload | 0 | 4 | 4 |
| Two messages sent once each across offline reopening | 3 | 4 | 4 |
| First save followed by restoration of both texts after reopening | 4 | 2 | 4 |
| Newer writing recoverable from an archive or backup after reopening | 4 | 0 verified | 4 |
| Undo restore from cover field recovers both texts | 0 | 0 | 4 |
| Same Undo followed by immediate keyboard Redo | 0 | 0 | 2 |

Each of the four new builds recovered both texts with Ctrl+Z from either field. This preserved chat and the changed pose in all eight trials. Both Sol runs passed immediate Ctrl+Shift+Z in both fields. Both Astra runs failed in both fields. In a separate rerun of the first Astra output, focus moved to the page body and clicking the cover field before Redo worked. The second kept focus inside the editor but cleared restore history on Undo. Clicking again did not help. These observations apply to these builds only.

## Reproduction and checks

The frozen inputs and model traces live alongside study.py. Inspect audit.csv for the 63-position replay trials and extra.csv for the second field and refocusing checks. Run audit.py and extra_audit.py with offline Playwright and Pillow. Gallery links preserve original votes. The local preview uses a sandbox and practice storage. Recovery tests use new pages in a shared browser context. An earlier measurement in one Sol output selected its hidden inactive editor. Calibration preserves those traces. The scored checks re-ran against the active textarea.

Review labels and cover framing at each width. One Sol case comes right up to the top of the stage. A clean page-width check does not establish that every object is clear of its overlays.
Both galleries passed 16 full-screen and 16 new-tab checks combined, plus 2,016 replay position checks across two widths. The no-skill comparison also preserved all three fields through eight live fullscreen editing tests. No recorded page errors in the replay sweep. Both disposable voting tests passed. The first compact/fullscreen smoke run timed out loading the gallery under concurrent load. The same test passed at both widths on rerun.
