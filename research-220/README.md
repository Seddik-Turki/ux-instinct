# UX Instinct 2.17.49 candidate

[Package](UX-Instinct-v2.17.49-candidate.zip) · [Label visibility study](../research-221/README.md) · [Interactive examples](http://127.0.0.1:48731/221/Review)

The scene manipulation cue adds one check for overlay contrast over light and dark camera views. The optional continuity reference covers camera motion, zoom, the opening angle and the presets. It recommends using the existing layout.

The prior Plinth sample exposed 13 potentially low-contrast text regions on five opening views. One orbit hint appeared readable at all four preset angles but nearly vanished against the floor on load. The diagnostic styling edits do not measure the generation effect of this candidate. Orbit Hall and Selvage remain frozen at 2.17.48.

147 unit tests, 334 archived cases, 45 gallery variations, 28 offline prompts and the 13 integration briefs with four exclusions passed. The translation suite still scores 53/54 on the ambiguous translation notes example. No installation or hosted generation scores for this revision.

Run build.py with the sibling 217 archive and study briefs. Run python -m unittest discover -s release, python coverage.py, python venue.py, python cases.py 220, python connect.py 220 and python integration.py UX-Instinct-v2.17.49-candidate.zip.
