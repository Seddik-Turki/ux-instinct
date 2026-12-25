# Helio · two interaction repairs

[Open both comparisons](http://127.0.0.1:48731/363/Review). Use Replay tests for exact movements. Each pair changes one interaction in a previous assisted build. These are local diagnostics, excluded from the model comparison.

## Orbit and tilt

In the first build the pointer ray became nearly parallel to the rotation plane. Intersecting the two could not supply a stable angle. At four visible grip points the original stayed at 26°. The repair locks the gesture to movement perpendicular to the projected axle for this camera orientation. Each drag reached 48° and returned to 26° when the pointer returned. The fallback is a control convention with empirical sensitivity. Its direction and feel still need a human vote.

## Resize while dragging

In the second build, re-intersecting the same screen coordinate after layout changed shortened the effective lever arm. The repair reprojects the grip and keeps an offset between it and the pointer. After reaching 46°, a two-pixel horizontal move had these effects.

| Width after resize | Original change | Repair change |
|---|---:|---:|
| 1080 | −3° | +2° |
| 1120 | −6° | +2° |
| 1160 | +15° | +1° |
| 1200 | +4° | +1° |

The initial exploratory Sol run reused storage. Only fresh-sol-* measurements count. Each independent run began at 18°. Escape restored the initial angle and each committed turn passed Undo and Redo. Neighbor angles stayed still.

trial.py runs the browser experiments. Run it in a clean copy to regenerate both cases. build.py checks origins and limited source edits. live.py reproduced all four recorded gestures in standalone tabs and checked all 16 replay images. The hub's isolated frame compatibility patch for chat applies to both sides of the first pair. Native fullscreen passed on both sides at 390 and 1280 pixels. Ballot QA used temporary storage.
