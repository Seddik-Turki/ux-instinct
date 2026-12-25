# Canvas fallback diagnostic

A frozen Folio app had a visible left handle near (144,308) at 1280 by 860. Dragging it 22 pixels horizontally did not move either door. The hidden shader error reported different precision for uEye between the two stages. A replacement 2D canvas had the correct CSS size and a 764 by 527 drawing buffer. Its transform still read 300 by 150 from the inactive canvas. Applying CSS dimensions alone did not fix this.

The visual target differed from the active hit area. Dragging at (297,499), originally on empty space, moved the left angle from 32 to 24 degrees. In a copy using the active drawing context's canvas for the transform, the visible handle lined up with that position. Another copy corrected the shader precision too. Both moved the same door by eight degrees. The other door stayed at 67. The corrected fallback projection still clips the bottom edge of the right door. These copies are diagnostics only.

Run diagnose.py then fix.py. Inspect log/trace.json, offset/before.jpg, fallback/before.jpg and both/trace.json. The original app and main results are unchanged.
