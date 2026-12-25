# Pendular keyboard history

[Open four comparisons](http://127.0.0.1:48731/386/Review). Use Replay tests to inspect both paths. These are the original round 382 builds, with fresh practice state in independent tabs. Use Full screen to retain the current state.

keys.py runs in offline Edge at 1280 px. Write a label and a chat draft, focus the visible cobalt range or slider programmatically or activate its angle button, then send five Right keydowns and one release. In a separate context skip the movement. Both paths use Ctrl+Z and Ctrl+Shift+Z. results.py checks source digests, capture hashes, trusted keydowns, repeat flags, and neighboring angles. This measures focus behavior after reaching a control, not keyboard discoverability.

All eight apps advanced from 30 to 35 degrees. All four controls cleared the chat on Undo, even before any scene change. Redo brought the text back. All four assisted builds kept both texts intact. Three reversed the held key as a single operation and redid it. One retained 35 degrees after Undo. No new models were sampled.

alternate.py isolates that miss. After a slider hold, Ctrl+Z on canvas or clicking Undo reached 34 degrees. The range change handler ended history on every repeat and the shortcut was scoped to canvas. In an experimental copy only, repair.py routes Undo from the range, and commits keyboard edits on keyup. All three paths returned to 30 and redid to 35. Empty history, two separate taps, Escape and preserved Redo passed. The repair is excluded from the A/B results and gallery.

Use Python with Playwright, Edge and Pillow. Run keys.py, results.py, alternate.py show1-astra-nudge and repair.py. gallery_build.py assembles the replay. QA verified 192 image and caption combinations over two widths, eight fullscreens and independent tabs, plus ballot update, retry and persistence in a temporary database.
