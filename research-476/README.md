# Composer history diagnostic

[Interactive comparison](http://127.0.0.1:48731/476/Review). Try the primary Folio comparisons before this diagnostic to avoid learning which build it uses. There is one matched pair. The two versions look the same.

derive.py preserves the generated app and makes a separate copy. In the copy, on a changed chat value requiring a reset, a new textarea replaces the old one and receives the same input, scrolling, composition, key and focus handlers. No styling or new controls. The patch is an experiment. It has not been verified with delayed sends, competing revisions or live composition.

test.py replays the same message, click Send, new draft, Undo twice and Redo once using both insertion and individual keystrokes. The original restored the previous message twice in the composer, with only one sent copy. The changed version restored the new draft, including after reopening. publish.py checks all 28 frames. standard.py and canvas.py exercised the live comparison in Edge at 390 and 1280 CSS pixels with standard settings and with accelerated 2D canvas off. Both tested fullscreen interaction, exit, independent tabs and replays. All eight paths reproduced the expected behavior.

A separate headless launch that modifies Playwright focus emulation and background settings for the multi-tab experiments sent fullscreen clicks to the containing iframe. It failed to open the chat in verify.py. See target.py for the event trace. The normal Edge launches reached the actual button. Recorded multi-tab trials in 475 use top-level pages, separate from the live gallery.
