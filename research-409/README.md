# UX Instinct 2.18.5 candidate

Folio exposed two independent failures. A successfully queued revision remained in the composer until delivery, and Ctrl+Z could reverse only half an edition. The revised version-history and messaging cue asks for immediate retirement of the exact queued draft and its Undo, and a single keyboard transaction across both restored texts. The change fits when there is room under the existing cap. Other routes keep their existing behavior.

The 2.18.4 archive is preserved. Run pack.py, then unittest discovery inside release, integration.py with the new archive, and regress.py. SHA-256 085a34b97de3a1c9f2aaae283b4b3de5c8b59d9d2e2f9277023879e004f17881. All 223 unit tests, 13 integration briefs and 4 exclusions passed. One of 107 historical brief outputs changed. Folio grew from 1306 to 1420 characters. See diff.json and cue.txt. No global installation. Study 410 tests generated behavior separately.
