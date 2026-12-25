# Held Send prototype

[Matched interactive pair](http://127.0.0.1:48731/481/Review)

The original is a frozen study 475 build. derive.py makes a separate copy. It captures the active project, saved draft revision and value on primary press, checks them at click and asks the embedded composer to check the same intent before sending. It preserves the existing transaction checks. The prototype skips a stale action and leaves the new draft visible. It adds no visual controls.

test.py repeats both interruption paths twice per version. All four idle cases sent one original copy. In both changed cases the original sent the replacement, and in both corresponding prototype cases neither message was sent and the replacement draft reopened. publish.py verifies source and capture hashes and sends no data outside the local review hub. verify.py verified the recordings, genuine fullscreen and independent new tabs, then exercised mouse click, Space and Enter in each version at both 390 and 1280 CSS pixels. These are Edge desktop viewports. The repeated held-press tests use synthetic messages on top-level offline pages.

This experiment covers an already synchronized initial draft and a single later revision. It does not establish correctness during a still-pending initial save, text composition, multi-pointer interaction, speech input or screen reader activation. A project using a different send policy should respect that contract. No prototype enters the main study scores.
