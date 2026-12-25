# Loom phone layout

[Interactive A/B](http://127.0.0.1:48731/321/Review) · One manually edited copy of a GPT-6.2 Sol app. This comparison isolates CSS and does not measure skill activation. Start at 320 × 640, drag sideways beside the cards, then scroll inside the schedule. Full screen uses your actual viewport.

The table's visually hidden text extended page width to 446 px on small screens. Adding position relative to the horizontal scroller kept the hidden text within that container. The original and edited table accessibility snapshots matched at all seven native widths (320, 390, 440, 441, 460, 600 and 1280). Page drift fell from 126 to zero at 320 and from 56 to zero at 390. The final column remained reachable. Accessibility snapshots do not establish actual screen reader behavior.

Run compare.py to build, then verify.py --native and verify.py --prep to check locally with Playwright and Edge. verify.py checks both versions at three internal sizes on two served review widths. All 14 native and 12 hosted-local observations passed. ballot_test.py used a disposable inbox. ../review-hub/fullscreen_test.py 321 checks both sides at two widths. Source and copy hashes are in scoped.json. Original experiment and diagnostic scripts are in research-319.
