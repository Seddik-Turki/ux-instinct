# Shader startup diagnostic

[Interactive comparison](http://127.0.0.1:48731/469/Review). A plain Beamroom build reported WebGL unavailable. In the same offline Edge context the browser could create a WebGL context. The program link log identified mismatched precision on the shared uEye uniform. See ../research-462/webgl_probe.py.

shader.py checks the original hash and creates separate copies. The only edit switches the fragment default from mediump to highp to agree with the vertex default. Both original trials displayed the error. Both edited trials showed the fixture and responded to orbit. The slider changed the angle and persisted after reopening on both sides. check.jpg shows the visual comparison. This demonstrates one renderer on one device. Check target precision support and real link logs before applying a similar change elsewhere.

results.py verifies captures and browser error state. verify.py checked the live fallback versus the rendered scene, fullscreen draft persistence, new tabs, all 32 replay steps across two widths, and keyboard switching. Study 462 retains the original failure.
