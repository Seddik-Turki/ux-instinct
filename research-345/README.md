# Pinwheel shader diagnostic

[Try the repaired pair](http://127.0.0.1:48731/345/Review) · [Original 341](http://127.0.0.1:48731/341/Review) · [Original 343](http://127.0.0.1:48731/343/Review)

The same Sol block produced WebGL startup failures in a control and a revised build. The generic fallback mentioned WebGL availability. A separate diagnostic copy exposed the real link error. A shared vector uniform was declared with default high precision in the vertex shader and medium precision in the fragment shader. The failed symbols were uEye and uForward respectively. Both applications ran in the same browser after changing only the fragment declaration to high precision. This is a demonstration for this browser. A production implementation needs matching precision supported by its target GPU.

The raw study scores retain both failures. These copies are excluded from benchmark totals. fix.py verifies the original hashes and a reversible single-line change. validate.py exercises real gestures on the repaired copies. gallery.py wraps the copies in the same review sandbox. The nested editor bridge is used only for the interactive review. The text and interaction scores in the native studies never use it.

Both tracked the 32° drag within 0.1°. The corrected control kept the late movement after Escape and failed undo. The corrected assisted app rolled back to 132° after Escape, undid to 132° and redid to 163.9°. After narrowing the viewport and moving two pixels the readings changed by 29° and 0.9° respectively. These are two individual cases. Full screen and independent tabs passed for both sides. The tab test typed in both fields, sent a message and verified the viewer error was absent.
