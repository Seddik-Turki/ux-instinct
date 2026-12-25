# Fine rotation · matched prototype

[Try two interactive comparisons](http://127.0.0.1:48731/425/Review). Use a mouse or trackpad. Switch to Full screen before dragging for more room. The adjacent arrow opens the same app in a fresh tab. Hold Shift while dragging horizontally. Try five degrees on the first screen, then thirty degrees and a one-degree correction on the second. Choose an interaction preference and submit. The artwork is identical.

This is one matched prototype, created from the second 2.18.11 Sol sample in research-423 because it showed the largest travel in research-424. No additional model generation was involved. The first pair compares the unmodified app and fine adjustment. The second compares two speeds. The reveal identifies the slower precision implementation. Sides are assigned by the browser. No human votes are assumed.

## Pixel sampling

Both screens were sampled from the original calibrated grips at each whole horizontal CSS pixel in a 40 px range on each side. For each screen count all nonzero displayed offsets from −10° to +10° found in either direction. Each reachable offset counts once regardless of direction. Median width counts sampled positions per target including zero for misses.

| Shift held | Reachable targets | Median positions per target |
|---|---:|---:|
| Original | 22/40 | 1 |
| 0.75° per pixel | 40/40 | 1 |
| 0.25° per pixel | 40/40 | 4 |

All 18 traces returned exactly to their start. The two ordinary diagonal drag traces were identical across all three implementations. The sampled positions describe opportunities to stop on a target. They do not establish completion time or user preference. Diagonal movement, alternate grips, subpixel input and longer paths may reach additional values. The prototype uses increasing horizontal motion for increasing numeric angles, even when normal rotation from that camera would run in the opposite direction. Releasing Shift mid-gesture may therefore reverse the direction of the next movement. The pose at the transition stays fixed.

Both modifications passed 25 pose checks each, including modifier transitions, a single Undo and Redo, Escape, tab switching and loss of capture with late release, retention of Redo, overshoot, resize, orbit, another camera angle, keyboard nudging and text editing. All four live sides passed the same drag, Undo and Redo checks in true fullscreen and independent tabs. Ballot submission, retry and revision were tested on a temporary database. Use create.py, sweep.py, score.py, interaction.py, live.py and ballot_test.py with the sibling studies and review hub. The main gallery is frozen.

