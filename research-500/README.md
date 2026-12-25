# Can you redo an earlier edit after cancelling a drag?

[Try the four blind pairs](http://127.0.0.1:48731/500/Review). Move the second flap with Right, undo that edit, drag the first flap and press Escape while holding the pointer. Move again, release and redo from the second slider. Replay tests also covers switching tabs.

In all eight assisted trials, cancelling restored the starting angle. Further pointer movement and release left it unchanged. Redo restored the second flap and the result survived reopening. The four plain builds accepted both arrow and physical input but never completed the initial Undo. In all eight plain trials, the first flap stayed displaced on interruption and moved again with the late pointer movement. With no successful initial Undo there is no independent evidence about their ability to preserve an existing redo entry.

These are new paths through the same eight Leafpress builds from study 488, four plain and four with automatic 2.18.28 guidance. Two repetitions of generation per model, one run per path. No extra prompts. Original measured grip coordinates, desktop Edge, explicit keyboard focus, trusted events and both slider readings. See protocol.md. The observations do not establish geometric accuracy.

Run cancel.py then scoring.py for cancel.csv. comparison.py creates the review page if absent. steps.py, ballot_test.py and verify.py checked both screen widths, all 144 replay images, fullscreen continuity, separate tabs and a disposable ballot.

