# Halftone · Preserve reading space

[Compare both layouts](http://127.0.0.1:48731/505/Review). This is a matched prototype using a second Halftone build with an overlapping Latest messages button. The original study is untouched.

The copy reuses space beside the draft status and shortcuts. The difference in conversation height was two pixels while visible and zero at the bottom. It leaves the text area unobstructed but moves navigation away from the conversation. Judge whether the button is easy enough to find.

The initial 390-pixel screenshot showed a button covering words. At widths of 320, 390, 680, 820 and 1280 pixels we recorded the initial view, a scroll, a multiline draft, a jump and returning to the top. The changed version had zero detected label intersections in all 25 states. Both versions retained the draft and reached the bottom. These checks cover this app at one viewport height. The [other prototype](http://127.0.0.1:48731/502/Review) used a different source app and reserved a separate row. The height costs are specific to their respective layouts.

Use derive.py, layout.py, publish.py on an unbuilt copy, verify.py and ballot.py. Browser testing uses Edge. No live ballot is created.

