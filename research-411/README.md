# 2.18.6 stability candidate

The previous Folio retest found duplicate SVG/editor IDs, missing checks for empty Undo groups and missing visible Undo. Shorten the non-iframe edition and chat cue and cover those cases. The frozen 408 prompt receives 1252 characters. Of the 107 historical prompts in regress.py only Folio changed relative to 2.18.4.

An initial draft missed explicit guidance for stable room IDs, visible draft revisions and nonempty drafts during storage events. See initial-suite.log. The corrected archive passed 223 unchanged tests including the added queue and startup checks, plus disposable installation checks on 13 briefs and four exclusions. See pack.py, suite.log, regress.py, diff.json and the integration result. No global installation. Archive SHA-256 492255ffb2278ea8c6fd3b8a91295bf7074bcdd767e54f286958d23d699036ce. Generated behavior is evaluated separately in 412.
