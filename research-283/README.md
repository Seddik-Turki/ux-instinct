# UX Instinct 2.17.66 candidate

[Candidate archive](UX-Instinct-v2.17.66-candidate.zip) · [Keyboard recovery A/B](http://127.0.0.1:48731/282/Reopen) · [Messaging and document A/B](http://127.0.0.1:48731/280/Review)

When a standalone 3D planner saves positions, end and save a keyboard movement on key release or loss of focus. A held arrow can be released elsewhere. The optional continuity reference gives the reproduction steps, including a separate check for unsaved pointer previews. The chat and briefing cue stays unchanged.

The failing Sol build recorded the completed action in memory but called save only on keyup. repair.py adds a write when an active keyboard group ends. On the local copy, the moved position survived focus loss and reload. The interrupted keyboard undo and redo sequence and the pointer reload test also passed. This is a manual experiment on an already known app. The original app and the original scores remain unchanged. The model-generation effect of this candidate has yet to be measured.

All 177 unit tests, 17 temporary installation examples, 45 venue examples, 12 challenges, 56 inventory cases and 105 briefing and chart cases passed. The archive comparison changed four of eighteen historical prompts, each from 1,437 to 1,448 characters. The 1,389-character Tideline cue stayed identical. No global installation.

Run build.py, python -m unittest discover -s release, integration.py with the archive filename, cases.py 283, venue.py, challenge.py, probe.py and archive_check.py. The separate repair.py uses local Edge with Playwright. SHA-256 8eeae2a5c6fd1e1ff365d6013cea9e2b038c5fcd47eef36c1d9cf65516bc0550.
