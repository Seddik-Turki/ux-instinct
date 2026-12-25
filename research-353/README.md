# Pinwheel · Send inside a sandboxed editor

[Try the diagnostic pair](http://127.0.0.1:48731/353/Review) · [Frozen study](http://127.0.0.1:48731/350/Review)

Type a message and click Send. Then try Enter. The original app used a submit button and a form listener in a child frame with scripts allowed and form submissions blocked. Edge reported that the sandbox blocked form submission. The disabled-looking outcome occurred even though the button was enabled. The original Enter handler bypassed the form and succeeded.

The diagnostic switches to a regular button and binds its click directly to the same send routine. It preserves the sandbox and existing Enter and composition handling. Both paths posted exactly once and cleared the draft in the diagnostic. The raw build still counts as a button failure in 350. Results apply to this implementation and browser.

Run direct.py with offline Playwright and Pillow, then gallery.py. original.json and direct.json contain source hashes, instrumented warnings and results. live.py verified the two standalone tabs. The hub fullscreen test passed at 390 and 1280 pixels.
