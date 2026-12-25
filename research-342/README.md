# Angular edits · 2.17.84

[Package](UX-Instinct-v2.17.84-candidate.zip) · [Pinwheel study](../research-343/README.md)

The 2.17.83 hook missed hinged parts in a 3D furniture studio. This revision recognizes explicit rotation of parts and stationary pivots, distinguishing them from orbiting the camera. It addresses grab offset, rotation planes, angular wrap, capture ownership, cancellation, resize, history and chat. It is the revision used in study 343. An additional 20-phrase exercise exposed incomplete support for modifiers and two false positives for toggling visibility. See 344.

Run python build.py against the 340 archive. Both copies of the router are patched. The local package passed 198 tests and 17 disposable installation checks. No global installation. SHA-256 025a757a31a00ebfa3ff1eecfe30f9fce61b6ddcdbf85b44c434137a674cb975.
