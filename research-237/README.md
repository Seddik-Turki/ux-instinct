# Mixed Arabic and English text

[Protocol](protocol.md) · [Results](results.csv) · [Visual experiment](http://127.0.0.1:48731/238/Review)

All ten runnable Foley apps correctly replaced the middle word, preserved the caret offset, inserted a newline with Shift+Enter and kept the message in the correct conversation. Nine retained the unsent text after reopening. One unaided build lost the draft, so the send test in that app used re-entered text. The other two original generations had already failed startup and were excluded from this follow-up.

Both the draft and sent message inherited left-to-right direction in every running build. All ten passed the text and line break assertions after sending. Those assertions cannot establish visual order. Captures in the 226 and 232 folders let reviewers compare the letter and punctuation positions.

Run language.py 226 and language.py 232 from this folder with Edge and Playwright, then run report.py. This measures browser insertion and the resulting text, without simulating a physical Arabic keyboard or IME.
