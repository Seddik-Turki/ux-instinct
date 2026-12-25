# Two lines, two directions

[Open the two comparisons](http://127.0.0.1:48731/238/Review) · [Original observations](../research-237/README.md)

Each pair compares the same generated studio app before and after a local change. The composer uses dir="auto". The sent body uses dir="auto" plus unicode-bidi: plaintext so the two paragraphs can have different base directions. No whitespace, markers or control characters are added to the text.

The first attempt, in checks, assigned one automatic direction to the whole sent body. Both reviewed screenshots then showed the English period on the left. The second attempt, in paragraphChecks, put the English period on the right and the Arabic question mark at the Arabic line end. Separate captures may show different delivery timestamps. Other input sequences, nested markup, leading Latin mentions and platforms need independent checks.

Run variants.py, test.py, paragraphs.py, compare.py and verify.py. The archived initial direction-only copies are retained at the root. verify.py compared all sixteen captured image payloads, verified typing and direction on mobile and desktop viewports, and checked the sample text with a clipboard stub. ballot_test.py tested Submit on a disposable server. Do not count these as new generated comparisons.
