# Preserve the position through a page shift

[Try the paired demo](http://127.0.0.1:48731/255/Review) · [Six test conditions](results.csv)

In each preview choose Shift on next drag. Drag the pyramid horizontally until the park moves down, then release without moving the mouse. Reset shift allows a repeat. The test control is present in both previews. The results file uses independent full-page tests without the extra button.

This is one controlled local change to the first assisted Sol Switchyard build. On movement and release, the adjusted version maps the previous screen point into the current canvas. A shifted canvas changes the ground coordinates of that point. The code adds the difference to the drag anchor before using the new pointer position. The starting pose remains available for cancellation and Undo. Resizing still cancels this app's drag.

| Motion after preview | Original displacement | Adjusted displacement |
|---|---:|---:|
| Page down 52 px, release | 2.997 m | 0 m |
| Page down 52 px, two more pixels right | 2.998 m | 0.064 m |
| Page up 52 px, two more pixels right | 2.990 m | 0.064 m |

The stationary-page checks produced 0 m and 0.064 m respectively in both versions. Escape restored the initial position in both. Undo and Redo reproduced all ten committed moves, including the unwanted ones. This exercise supports the mechanism for translation with a fixed camera. It does not cover every camera, canvas transform or wheel interaction.

Run build.py, exercise_local.py, report.py, gallery.py and compare.py. The live test verified drag, release and reset on both sides. verify.py matched 168 table rows and 72 screenshot placements at desktop and phone widths. ballot_test.py ran against a disposable server.
