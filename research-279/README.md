# UX Instinct 2.17.65 candidate

[Archive](UX-Instinct-v2.17.65-candidate.zip) · [Development probes](probes.json) · [Historical hooks](archived.json)

The frozen Tideline request contained an editable visitor briefing alongside a tide chart. The earlier automatic hint recognized offline chat and chart topics, but deferred checks to a tool and left the briefing unprotected in fallback mode. The new candidate recognizes editing briefings, bulletins, announcements and handovers. It distinguishes a report inside a requested app from a request to write a report. With a simple chart, the editor and chat guidance has priority and a short chart cue remains. Interactive chart builders keep the earlier route.

Focused editing and chat guidance activated in 50 of 50 wording variations versus 8 previously. Guidance remained byte-identical on 48 exclusions, six interactive chart cases and the 17 earlier archived briefs. Only Tideline changed in the archive comparison, from 555 to 1,389 characters. This is a development set. See 278 and 280 for actual app comparisons.

Run build.py, probe.py, archive_check.py, python -m unittest discover -s release, integration.py UX-Instinct-v2.17.65-candidate.zip, venue.py, challenge.py and cases.py 279. All 176 unit tests, 17 temporary installation checks, 45 venue examples, 12 challenges and 56 inventory examples passed. Candidate uninstalled. SHA-256 a5905a43ba40d5a5381672671c3a839519d4f5aec2aad3361d252f5b24a11ebe.
