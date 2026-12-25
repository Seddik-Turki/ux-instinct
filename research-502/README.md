# Make room for Latest messages

[Compare the same app with one CSS change](http://127.0.0.1:48731/502/Review). This is a matched layout test. Neither side counts as a new model result. The original generation in study 497 stays unchanged.

The floating button sat within the last 44 pixels of the conversation and covered words at 390 and 680 pixels on opening. The copy places the button between the scrolling area and the composer. While visible it reduces the height of the conversation by 46 pixels. Is that trade worthwhile? Compare the two views before revealing the change.

layout.py checks opening, scrolling, a four-line draft, Latest messages and returning to the top at 390, 680 and 1280 pixels. The copy had no detected text intersections in those 15 states. Both versions reached the bottom and retained the draft. The CSS change addresses this app only. It does not imply all floating controls should move.

Run layout.py, publish.py if the page is absent, verify.py and ballot.py. QA checked all 30 images, Click, Space, Enter, true fullscreen, keeping live drafts, separate tabs and a disposable ballot. These are Edge results at simulated viewport widths.

