### Recheck angle labels while moving

For existing overlays, measure the full badge and nearby protected areas in viewer coordinates. Include the title, subtitle, controls, instructions and other badges. Check phone, split and desktop widths at rest, after orbiting and after zooming. Text rectangles alone can miss an opaque badge obscuring the next line. Keep the current placement when clear. When blocked, choose a nearby clear position and connect it to the original projected anchor. Keep pointer handles usable. Avoid changing the camera, shrinking the model or adding a legend to solve a local collision. Check depth, offscreen anchors, performance and jitter as the view moves.

### Separate sensitivity from a resize jump

In fresh runs, grab the same visible point and move to the same angle. Keep holding. In one run resize the viewport. In the other keep it fixed. Record the angle before moving again, then move one pixel and reverse several pixels. A stationary cursor should not change the angle. Compare against ordinary pointer sensitivity. Avoid testing only at a mechanical stop. Recompute projection before rebasing the grab at the current pose. If continuity is impossible, roll back cleanly, preserve Redo and ignore the late release. Check Escape, release and reopen. Confirm sibling parts stayed put.

### Distinguish slow saving from no persistence

For a draft expected to persist, confirm one edit, make a second, immediately close and reopen twice. Repeat in a fresh copy with time for the normal save to finish. If both runs lose the edit, inspect draft identity, storage and the reopen path before changing debounce delays. An immediate-only loss suggests an unfinished write. Test ordinary closure separately from a crash. Use synthetic non-sensitive text. Respect intentionally ephemeral or private fields.
