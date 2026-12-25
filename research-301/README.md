# UX Instinct 2.17.70 candidate

[Candidate package](UX-Instinct-v2.17.70-candidate.zip) · [Folio evidence](../research-297/README.md) · [Manual repair examples](../research-300/README.md)

The editing guidance now requires persisting the chosen revision ID even when no characters changed. A fresh tab should use that ID if it still names a current revision. The optional continuity reference covers an older version, saving without typing, keeping the other version and dealing with superseded choices.

A new test exposed a second omission. The longer cards for editor, chat and outbox consumed the routing budget before a requested static chart could be included. The compact guidance now sees whether the chart matched before those cards were trimmed. It adds the short axis and unit check only when appropriate. An intermediate failure is in initial-chart-failure.txt.

Run build.py, python -m unittest discover -s release, probe.py, publishing.py, cases.py 301, venue.py, challenge.py, history.py, archive_check.py and integration.py with the zip file. All 181 unit tests, 105 legacy probes, 100 publishing variations including the original prompt, 56 inventory cases, 45 venues, 24 challenge cases and 17 temporary installation checks passed. Of 77 saved briefs 35 changed by one character in length. The other 42 cues were identical. All stayed within 1,450 characters. Folio now receives 1,367 characters.

This is a package and routing test. The 2.17.69 Folio A/B scores precede this change. No new app generation study has evaluated 2.17.70 yet. No global installation.

SHA-256 00afa25019605597e1156eb6f45f8be62c49f2e277930aea6577c9d0b4399482.
