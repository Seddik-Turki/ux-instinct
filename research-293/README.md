# When focus moves from the scene to the title

[Daybreak interactive pairs](http://127.0.0.1:48731/284/Review) · [Test script](transfer.py)

A follow-up on the same eight builds from 284, using 2.17.66. Choose the blue pedestal, hold Right, click the title before releasing Right and then release the key. Append XYZ. Press Left, Shift+Left and 9. Undo and redo the text change. Click the pedestal again, tap Right, then press Ctrl+Z twice.

All eight builds selected and replaced the middle letter correctly. All four controls reverted the title to its initial text after the two scene Undos. All four assisted builds retained the edited title, returned the pedestal to the end of the held key movement on the first Undo and to its original position on the second. This is evidence for distinct scene and text histories. Run transfer.py in this directory with Playwright, Pillow and Edge. The test uses three keydown events with a single keyup in the new field and reads all three positions. Timing and key repeat may differ with a physical keyboard.

This is a development test on existing outputs. Count each build once, even when comparing with camera and recovery tests on the same app. The original gallery has live demos. This follow-up has no additional prerecorded sequence.
