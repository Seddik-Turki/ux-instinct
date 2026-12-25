# Footlights WebGL startup

[Interactive comparison](http://127.0.0.1:48731/261/Review) · [Browser checks](checks.json)

One original Footlights control reported that WebGL was unavailable. Edge created a WebGL context but the program failed to link. Its vertex and fragment shaders declared the shared integer uMode without matching default precisions. The only change to the app was to give that uniform explicit mediump precision in both declarations.

At 390 and 1280 pixels with both default Edge and the SwiftShader configuration, the original displayed its fallback and logged a precision error. The corrected file showed a stage, logged no errors and changed the staircase coordinates after dragging. The comparison loaded both versions, switched widths and supported keyboard movement in the corrected list. The two launch configurations do not imply two distinct physical GPUs. The frozen comparison still records the original failure.

Run build.py, verify.py and compare.py. Run live.py against the local hub and ballot_test.py with the disposable server.
