# UX Instinct 2.18.22 candidate

Local candidate archive SHA-256 7fa1fc0dd2e7fe5676db240147c457672447ee2053ff73f5f5a8424fcb41e6ac. No global installation. The frozen Beamroom trial uses 2.18.21. No model score is claimed for this local change.

Studies 463 and 464 exposed coordinate shifts from scrolling while dragging. Expand the existing grip reminder to include page motion alongside resize. The longer procedure in commands.md covers projection, offset, sibling angle, release, cancellation and ordinary page scroll. No UI additions.

Run pack.py, python -m unittest discover -s release, stress.py, regress.py, integration.py UX-Instinct-v2.18.22-candidate.zip, activation.py and inline.py. All 243 tests passed. Eight combined variants remained within 1450 characters with the earlier tested cues. Ten of 119 historical inline outputs changed. Integration passed 13 briefs and four exclusions. The temporary install reproduced routing on four ordinary cases and all 12 inline case variants.
