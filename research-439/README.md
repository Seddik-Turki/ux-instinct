# Wings · Click Send after reopening

[Compare the two versions](http://127.0.0.1:48731/439/Review). Try both before revealing. Use Painter chat. Check that clicking Send adds one message and clears the draft. Repeat with Enter. Type again, undo twice, redo once. The replay starts from a draft persisted across visits.

The generated version uses a submit button in an embedded editor that permits scripts but blocks forms. Clicking the button leaves the message in the composer. Enter calls the sending function directly and works. The matched hand edit changes the button type and binds its click to the same handler. It preserves the sandbox, layout, keyboard handling and storage. This is a diagnostic on a known failure, separate from the model comparison.

In fresh local Edge contexts the prototype sent once on both paths, emptied the composer and preserved only the new draft through Undo, Undo, Redo and reopen. The unmodified version completed that cycle via Enter only. The live review passed the click and keyboard checks on both sides at 390 and 1280 CSS pixels, including fullscreen, independent new tabs and 64 replay positions. See results.json and qa.json.

For reproduction use paired.py in a clean copy of this study with the original sibling folders. It verifies the original bytes and saves two case manifests before running both methods. The script refuses to replace an existing gallery. Run verify.py against the review hub. Use Python with Playwright, Pillow and Edge.
