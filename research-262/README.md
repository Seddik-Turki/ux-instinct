# A selected object can still miss arrow keys

[Try the keyboard comparison](http://127.0.0.1:48731/262/Review) · [Ten original-file traces](keys.json)

One assisted Footlights build explicitly blurred the active element during pointerdown. The scenery inventory and stage both highlighted the clicked staircase, yet Right reached the page body. The handler accepted arrows only on the canvas. Clicking the inventory and pressing Tab to reach a row also left keyboard events outside that handler.

The local variant focuses the canvas after clicking a piece. It also accepts unmodified arrows and Shift arrows on a scenery button and targets that button's piece. It retains the original movement direction and distance, Undo, Redo and input behavior. The appearance is unchanged apart from native focus feedback.

Arrow movement plus Undo and Redo worked in zero of three original and three of three adjusted paths in Edge. Title caret movement remained native. The coordinate input did not move the scenery when pressing Right. Live gallery checks confirmed list selection, movement, Undo and Redo at wide and narrow widths. These results do not prove screen-relative direction in every view or repeat grouping. This is an isolated adjustment to the original HTML. It does not count as a new generation.

Run build.py, test_keys.py and compare.py, then live.py and ballot_test.py. The latter uses a disposable server.
