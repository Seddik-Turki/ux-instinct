# UX Instinct 2.18.26 candidate

Local archive SHA-256 2ce0e7fc86941ed321a1bb7e4d492b3935abaf84e75d169ce117fdaeb0e031b9. No global installation or hosted score for this version.

The [remote Send study](http://127.0.0.1:48731/479/Review) showed the value of syncing a draft. The [interrupted press study](http://127.0.0.1:48731/480/Review) found that all eight assisted apps could send the replacement when the draft changed under a held button. A [separate prototype](http://127.0.0.1:48731/481/Review) kept the new text unsent and retained ordinary click, Space and Enter activation. See study 481 for scope and limitations.

The inline guidance now asks that a revision remain unchanged from press through activation in combined apps with shared history. Some shorter explicit shared-draft briefs get a longer version. Optional commands.md explains checking the target and revision again in an embedded editor and at commit. Known conflicting requirements are excluded by phrase checks. These cannot cover every wording. An already full cue keeps its prior text if the new version cannot fit.

Run pack.py from here with the original 2.18.25 archive, then python -m unittest discover -s release, stress.py, regress.py and integration.py UX-Instinct-v2.18.26-candidate.zip. All 248 unit tests passed. Integration passed 13 briefs and four exclusions. The eight stress cases stayed within 1,450 characters. Eleven of 120 historical inline prompts changed. The Folio guidance now contains 1,449 characters. These tests establish routing and packaging, not model uptake.
