# Tideline · composing Japanese text

[Data](report.csv) · [Original apps](http://127.0.0.1:48731/285/Review)

The same 12 builds from Tideline were tested in separate Edge contexts. The test inserts 朝日 at the start of the briefing, sends 港, and starts a new message containing 海辺. It checks storage during each uncommitted reading, then inspects chat and briefing in fresh tabs. The three probes sample localStorage at one second. They cannot detect a shorter write followed by deletion or storage elsewhere.

The strict trusted-event criterion failed on all twelve. In an independent plain textarea and an iframe textarea the browser protocol produced trusted compositionstart and input events, then compositionend with isTrusted false. This also happened with Tab and focus loss in a separate local check. The results below describe browser-protocol behavior only. Physical IME behavior remains unverified.

All 12 showed the expected preedit text and the final committed values. Three of four controls contained at least one uncommitted reading in localStorage. None of the eight assisted builds showed one at the sampled times. All eight assisted builds and three controls restored the committed briefing, sent message and new draft. One control dropped the draft.

Run calibrate.py, compose.py 278, compose.py 280 and audit.py. The raw records retain the original strict failure. The separate calibrated column compares event types and trust flags with the two plain controls. It collapses adjacent identical listener observations when the same chat field was reused twice. It does not convert the strict result to a pass.
