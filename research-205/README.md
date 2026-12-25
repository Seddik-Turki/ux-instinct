# UX Instinct 2.17.44 candidate

[Package](UX-Instinct-v2.17.44-candidate.zip) · [Send timing lab](../research-204/README.md) · [Router retest](../research-203/README.md) · [3D findings](../research-201/README.md)

In standalone mixed text and chat flows the inline cue now calls for focus before waiting. The optional continuity reference adds first-character and delayed completion checks, cross-tab saving, recovery of unsaved descriptions and a 3D Redo check after cancelling a different object's drag. Keep mobile keyboards and intentional focus changes under user control. This is a local candidate. No installation or public release changed.

Run build.py alongside study 202, then python -m unittest discover -s release, python coverage.py, python connect.py 205, python cases.py 205 and python integration.py UX-Instinct-v2.17.44-candidate.zip.

142 unit tests passed. Archived coverage passed 334/334, offline intent 28/28, translation intent 53/54 with the pre-existing translation notes ambiguity. The disposable integration checked 13 briefs and four exclusions. The Kiln cue is 1,398 characters. Joinery remains 1,290 characters. The generated examples in 203 tested 2.17.43. No hosted generation has evaluated 2.17.44. Focus timing alone cannot make a delayed dispatch atomic.
