# Halftone · Send from a different tab

[Plain vs 2.18.30](http://127.0.0.1:48731/501/Review) · [2.18.29 vs 2.18.30](http://127.0.0.1:48731/501/Revision)

Start a draft, open Link tab and send it there. Return to the first tab, type again, undo twice and redo. Replay tests includes a second path with an extra click in the original composer. Full screen preserves your work. New tab is isolated. Submit saves locally.

All twelve apps in [the Halftone study](../research-497/README.md) shared the draft, sent one copy, cleared the text and let the user type without refocusing. Every first and second Undo produced an empty field. The failure appeared only at Redo.

- In all eight trials with 2.18.30, Redo restored only the new draft. It survived reopening.
- In all sixteen other trials, Redo restored the original sent text twice. Reopening retained it. This did not send extra copies to the conversation.
- Clicking in the composer before typing changed none of these outcomes.

This is a follow-up using the same frozen builds and two paths per app. Browser input inserted the entire string at once. Results do not predict typing history boundaries in every browser. See protocol.md and metrics.csv.

Run trial.py, evidence.py, comparison.py if unbuilt, steps.py, steps.py Revision, ballot_test.py and verify.py. All 288 images across the two galleries matched. Browser checks covered narrow and desktop layouts, fullscreen state and independent tabs. The voting test used disposable storage.

