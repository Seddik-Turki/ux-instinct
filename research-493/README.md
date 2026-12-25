# A draft returns to the same words

[Matched comparison](http://127.0.0.1:48731/493/Review)

The app and pointer validation fix are the two frozen copies in study 490. The repeated original traces are from study 492. replay.py runs the same paths on the fixed copy. results.py checks the code and replay hashes and both repetitions.

Both versions sent exactly one original message when the second tab did nothing. When the other tab replaced and then retyped the original text, both versions observed the intermediate text. The original sent on release both times. The patched version kept the draft unsent and available after reopening both times. A fresh click then sent exactly one copy. No direct design changes were made.

This is one matched desktop Edge prototype. verify.py checked ordinary clicks, Space and Enter at phone and desktop widths, fullscreen continuity, independent tabs and replay content. ballot.py used a temporary database. The prototype is excluded from the original model scores.
