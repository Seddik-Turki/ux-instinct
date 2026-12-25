# Episode title fit on narrow screens

[Compare the two layouts](http://127.0.0.1:48731/248/Review)

One Nightjar app displayed the English episode title outside its button at six of 18 sampled widths. At 381 pixels the title extended 11.8 pixels beyond the button, leaving just 2.2 pixels before the adjacent thumbnail. This is a boundary and spacing warning. The title and thumbnail rectangles still had a positive gap. It was easy to miss with a page-width test.

The local CSS variant stacks wide thumbnails over the titles through 470 pixels and keeps titles at 13 pixels. This uses more vertical space. Both layouts keep the existing navigation structure, locale switching, active state and all three illustrations. The adjusted layout had no title escape over 1 pixel across 36 viewport and language combinations. Tests used synthetic data at desktop Edge device scale.

Run measure.py, then compare.py. verify.py checked 40 capture placements across 390 and 1280 pixel review windows, and switched the episode and language in all four live panels. ballot_test.py verified Submit in a separate server. This is one local layout study. Its votes and adjusted HTML are excluded from study 244.
