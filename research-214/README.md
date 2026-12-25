# UX Instinct 2.17.47 candidate

[Candidate package](UX-Instinct-v2.17.47-candidate.zip) · [Frozen Plinth brief](../research-213/brief.txt)

Plinth activated the photo gallery route as well as movement and media. That combination selected a 574-character fallback and skipped the held-key and collision checks. Replacing “art gallery” with “venue” alone still missed the keyboard check because the inventory was described through positions.

This revision recognizes a physical art or exhibition gallery in a spatial editing brief and a positional inventory of scene objects. It keeps explicit photo gallery requests, disabled keyboard controls and static inventory exclusions. Its Plinth cue is 1,191 characters. No persistence guidance was added for a brief mentioning a kiosk. A kiosk in the scene is ambiguous with a device shared by visitors.

Run build.py with the 211 archive and 213 brief available, then venue.py. The 45 diagnostic examples vary the same brief. They score routing and cue length, with 16 passes for 2.17.46 and 45 for this revision. These are targeted development cases, not new application trials. Plinth remains on 2.17.46.

145 unit tests passed, plus 334 archived router examples, 28 offline cases, and 13 integration briefs and four exclusions. Translation tests remain 53/54 due to the ambiguous translation notes example. Reproduce using python -m unittest discover -s release, python coverage.py, python connect.py 214, python cases.py 214 and python integration.py UX-Instinct-v2.17.47-candidate.zip.
