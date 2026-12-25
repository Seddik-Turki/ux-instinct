# Wheel behavior in the 3D viewer

[Plain vs 2.18.18](http://127.0.0.1:48731/460/Review) · [Revision comparison](http://127.0.0.1:48731/460/Revision)

In the live scene try the wheel, then click the viewer and try again. Replays show hover trials. These products were asked for orbit and independent hinges. Zoom was unspecified. This follow-up was prompted by inspecting the source and is exploratory.

Two of four plain viewers zoomed on hover. A third required a click. None of the eight assisted viewers zoomed in the tested workflows. Five assisted builds scrolled the page on the outward movement. No hinge angles changed. In one assisted app the midpoint click transferred focus to a button. These results describe the tested gestures and positions. They do not rule out other camera controls.

measure.py ran 24 independent trials on unchanged apps at a calibrated wing location and between wings. evidence.py validated trusted wheel delivery, hashes, pose, scrolling and image change in a region extending beyond the two grips. The percentage is the share of pixels differing by more than 16 grayscale levels from a stationary reference. A change over 2% and three times baseline flags a possible response. Page movement alone can also produce large changes. See metrics.csv.

click_first.py repeated the center trial after clicking in each of the 12 apps. confirm.py verified these captures and produced clicks.csv and confirm.jpg. The three responding builds visibly enlarged and returned to their initial framing. Each consumed all four wheel events without moving the page. This test covers one desktop browser. Touch and trackpad behavior, browser shortcuts and gesture latency remain untested.

verify.py checked 128 replay images for each comparison, two viewport widths, desktop fullscreen and fresh tabs. ballot_test.py used temporary storage. The 2.18.21 candidate is a follow-up and did not generate any of these apps.
