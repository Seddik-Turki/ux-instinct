# Soundcheck · Two-finger drag follow-up

[Plain vs revised](http://127.0.0.1:48731/98/Review) · [Previous vs revised](http://127.0.0.1:48731/98/Revision)

Use the existing study 98 ballots for these exact apps. A vote updates that same review. Standalone files keep votes in the browser. No new generations or changes to app code.

Start dragging the blue drums, keep that finger down, move a second finger over the red keyboard, then continue the first drag. Release both. Check the keyboard and bass stayed still. Undo once, then redo. Use a touch screen for the manual gesture.

Edge emulation at 1280 CSS pixels recorded two pointer contacts on the canvas and measured the displayed coordinates after each phase. Three of four plain and three of four previous builds kept the first finger in control. All four revised builds did so. Only the four revised builds restored the starting coordinates with one undo and reapplied the move with redo. The previous builds used a shorter fallback after failed tool lookups. These observations cover two samples each from Astra and Sol per arm. They do not establish physical touchscreen behavior or independent finger release order.

See results.csv and outputs for the traces. Run multi.py with control, guided or revised from this study folder using Playwright and the sibling study 98 harness. Run report.py to rebuild the summary.
