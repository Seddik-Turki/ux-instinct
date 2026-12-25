# Composition after a 3D edit

[Plain vs 2.18.18](http://127.0.0.1:48731/459/Review) · [2.18.15 vs 2.18.18](http://127.0.0.1:48731/459/Revision)

Use Replay tests and choose Proposal or Chat. At Start composing, the provisional marker should be visible only in the field. After confirmation, look for the confirmed marker. Retained history can keep a marker in storage after Undo.

All four plain builds wrote provisional proposal text to localStorage and three also wrote provisional chat text. The remaining plain chat did not save the confirmed draft either. Neither assisted version wrote provisional markers in any of its four builds. All assisted builds saved and recovered the confirmed edit for each field. All 12 builds moved the left wing, retained the pose through composition and reopening and supported Undo then Redo for the text.

measure.py ran both fields separately in each unchanged Foldline output. watch.py repeated all 24 scenarios while listening for browser DOMStorage add/update events. Each event records only marker presence and phase. Observed additions or updates agreed with all the primary snapshot findings. Primary and repeat outcomes matched for every build and field. metrics1.csv and metrics2.csv are derived by evidence.py. This is a single product with four samples per condition. The newer candidate was excluded. Local persistence does not imply network exposure. Marker absence cannot rule out encodings or other storage. See protocol.md.

Both blind galleries show the first runs. steps.py checked desktop fullscreen and fresh tabs plus captions, hashes and visibility at 390 and 1280 px. verify.py matched all 128 replay images per gallery. ballot_test.py used temporary voting storage.
