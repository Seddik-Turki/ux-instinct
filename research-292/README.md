# UX Instinct 2.17.68 candidate

[Candidate archive](UX-Instinct-v2.17.68-candidate.zip) · [Blind study on the previous version](../research-291/README.md)

The hook now asks agents to open the chosen version in a fresh tab. The optional continuity reference explains how to separate temporary previews from the saved revision for a field. No extra controls are requested outside a conflict. The Marigold cue grew from 1,365 characters to 1,366. Archived planner prompts kept their keyboard and canvas cues.

In one Sol app, the chosen announcement was saved but the preferred version ID was held in session storage. A new tab opened the other draft. Run proof.py with Edge, Playwright and Pillow to replay both recorded conflicts against that original and an isolated manual repair. The repair uses the saved text to find the corresponding current revision when there is no tab preference. It restored the complete selected announcement and kept the correct chat send. Equal texts can have distinct revision IDs, so this small example is not a general conflict resolver. The package itself has yet to be measured in a fresh generation study.

Run build.py and python -m unittest discover -s release. Then run probe.py, cases.py 292, venue.py, challenge.py, archive_check.py and integration.py with the zip path. All 179 unit tests, 105 prompt probes, 56 inventory cases, 45 venue examples, 12 positive and 12 negative challenges and 17 temporary installation checks passed. No global installation. SHA-256 2a9bfaa322c29bc1f002b99eb538141c2f8341b2057ff896a57360c4b19c84a9.
