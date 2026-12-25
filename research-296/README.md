# UX Instinct 2.17.69 candidate

[Candidate archive](UX-Instinct-v2.17.69-candidate.zip) · [Routing examples](publishing.py) · [Frozen follow-up protocol](../research-297/protocol.md)

The publishing brief in 295 detected chat and an editor but gave only a 514-character fallback and a request for additional checks. The prose detector did not recognize back cover copy. It also treated “exchange messages with” as part of the object being edited, and the delivery check missed the offline switch in that wording.

The new route recognizes an editable blurb, jacket text or cover copy as the direct object of an edit action. It separates a second messaging action and connects an explicit exchange of messages to offline controls. Existing filters for storage, read-only surfaces and unrelated offline controls still apply. The full 1,366-character cue includes the fresh-tab check. This is an automatic prompt hook change. The visual design stage stays unchanged.

On this local development set, the complete cue activated on the exact brief and 56 of 56 positive variations, up from 12 of 56. It stayed off for all 43 exclusions. Those exclusions check for the full recovery cue, not the absence of every other UX topic. Matching a prompt cannot prove app quality. Of 77 saved synthetic briefs with a brief.txt file, only 295 changed. All were within 1,450 characters.

Run build.py, python -m unittest discover -s release, publishing.py and history.py. Also run probe.py, cases.py 296, venue.py, challenge.py, archive_check.py and integration.py with the zip path. The 180 unit tests, 105 legacy probes, 56 inventory cases, 45 venues, 24 challenge examples and 17 temporary installation checks passed. No global installation.

SHA-256 29dbe216778fcaf6ae5566040ca622d267203e04990ee79775c8405bca3f70bd.
