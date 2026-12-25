# UX Instinct 2.17.76 candidate

[Package](UX-Instinct-v2.17.76-candidate.zip) · [Wording checks](editorial.json)

The frozen Offprint prompt in 325 reached the ordinary writing route in 2.17.75 but missed the local multi-editor guidance. The new rule recognizes edits to an article itself in a standalone HTML app using localStorage or IndexedDB. It distinguishes a person using an app to edit an article from a request to write one. A browser store used “for the backend” can now route in the same way as “as the backend”.

The initial draft affected a non-standalone workspace and missed a browser storage phrase. See first.log. A second draft missed “edit the article” because the general writing exclusion ran before the role check. initial.json preserves the wording failures. The final output for Offprint contains the cross-tab Send cue in 1,401 characters. Its previous cue contained 1,028.

Run build.py, editorial.py, python -m unittest discover -s release, units.py, probe.py, publishing.py, cases.py 326, venue.py, challenge.py, history.py, archive_check.py and integration.py UX-Instinct-v2.17.76-candidate.zip. The final build passed 187 tests, 17 installation checks and 95 development wording cases (26 earlier misses). None of the 81 historical prompts changed. These are routing results, not evidence that generated apps implement the guidance. No global installation.

SHA-256 b64d2c90091a9a148e36550c38fa6e1c278170b08c9010295d561d545900f86c.
