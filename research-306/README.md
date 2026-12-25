# UX Instinct 2.17.71 candidate

[Package](UX-Instinct-v2.17.71-candidate.zip) · [Daybreak hit testing](../research-304/README.md) · [Landscape repairs](../research-305/README.md)

The scoped object inventory guidance now tests rendering and picking at 568 × 320. The continuity reference explains how to distinguish geometry hidden by the camera toolbar from incorrect picking coordinates. Existing label placement, keyboard focus, history grouping and native input checks remain. The Daybreak cue shrank from 1,448 to 1,446 characters. The Kiln prompt stayed unchanged.

Run build.py from this folder using the preserved 2.17.70 archive in study 301. Run python -m unittest discover -s release, then probe.py, publishing.py, cases.py 306, venue.py, challenge.py, history.py, archive_check.py and integration.py UX-Instinct-v2.17.71-candidate.zip. See the corresponding logs.

All 182 unit tests and 17 temporary integration checks passed. The routing suites passed 105 legacy probes, 100 publishing examples, 56 inventory examples, 45 venues and 24 challenges. Of 80 saved briefs, 20 changed and none exceeded 1,450 characters. No global installation. The model comparisons in studies 303 and 304 used earlier versions. This candidate has routing and installation evidence only.

SHA-256 070581246165cbfa4c910fead41d9a5a8bebd475942e43e9ba5818c686026380.
