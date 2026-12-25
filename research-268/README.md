# When the chair and its hit area disagree

[Try the interactive pair](http://127.0.0.1:48731/268/Review). Both sides are local repairs of the same second Astra assisted build in round 264. No original score has changed.

1. The shader named a float patch, a reserved word. Renaming both references to lightSpot restored visible geometry. WebGL 2 was available.
2. Both variants in focus-keys.json still missed the visible chair at (346,450). Restricting the movement shortcut to canvas and item buttons fixed the independent Front button error.
3. Both gallery sides include those changes. The single remaining difference is a sign in floor(). The shader subtracts a vertical camera offset from the world position. Undoing the screen displacement requires subtracting 1.35 times the cosine of elevation from the downward screen coordinate before dividing by the sine. Adding it displaced the hit area.

In keys.json the shared baseline passed four of seven checks. Subtraction passed all seven including click and Right, drag, resize, Undo and Redo. The original canvas miss was a trusted pointer event inside the blue chair. The gallery reproduced the picking difference using visible blue pixels at 390 and 1280 px and verified Undo. The experiment is specific to this orthographic projection.

Use focus-build.py for the intermediate local trial, then build.py, compare.py, live.py and ballot_test.py with Edge, Playwright and Pillow. Submit used a disposable database.
