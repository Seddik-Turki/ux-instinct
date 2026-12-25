# Same words after another tab edits a draft

[Plain vs expanded](http://127.0.0.1:48731/492/Review) · [Automatic vs expanded](http://127.0.0.1:48731/492/Revision) · [Matched fix](http://127.0.0.1:48731/493/Review)

Open Replay tests. Compare an idle visit with a second tab replacing Panel 64 with Copy 27, then typing Panel 64 again. The words in the first tab match at press and release in every trial. Under a revision-based contract the second path requires fresh authorization. A content-only or intentionally cancel-on-blur product can have different requirements.

## Builds passing twice out of four

| Check | Plain | Inline | Expanded |
|---|---:|---:|---:|
| Shared initial draft | 2 | 4 | 4 |
| Idle peer and durable send | 1 | 4 | 2 |
| Retyped words held for fresh send | 0 | 2 | 4 |
| Both paths | 0 | 2 | 2 |

All 48 trials received trusted pointerdown, tab visibility changes, pointerup and click. All 16 assisted retyping trials recorded a remote storage event with the temporary replacement while the original tab was hidden. In 13 of those trials the original editor also contained the temporary text when sampled. This single observation is timing dependent.

Four plain apps sent on release after retyping. Two never shared the initial draft. In the inline group two apps sent on release even though the second tab had committed the replacement. One cleared the captured revision and used the latest revision as a fallback. The other still showed the old text at the intermediate check. Both expanded Sol builds canceled idle clicks. They preserved the retyped draft but did not distinguish a harmless visit. These observations support testing both paths together. They are not estimates of incidence.

## Verification

The frozen apps, selectors and preview adapter are from study 488. The tests used unmodified standalone apps in desktop Edge with actual same-origin tabs. Each of 12 apps had two fresh trials per path. trial.py records captures. evidence.py checks source and screenshot hashes, event order and message counts before and after reopening. See results.csv. The same initial text after the remote edit cannot alone prove a specific implementation.

Each blind gallery includes 320 verified replay frames. steps.py passed 390 and 1280 CSS pixel viewports with fullscreen and isolated new tabs on desktop. The first QA attempt used a stale menu label and was corrected before the full rerun. ballot_test.py checked saving and retry in a temporary database. The live previews emulate storage and retain the one documented editor transport adaptation from study 488. Reused designs can be familiar to earlier reviewers.
