# UX Instinct 2.17.43 candidate

[Package](UX-Instinct-v2.17.43-candidate.zip) · [Before](kiln-199.txt) · [After](kiln-202.txt) · [Development checks](stress-202.json)

The ceramics desk in study 200 had chat, offline mode and editable descriptions. The old route recognized all three, then excluded mixed editing because it saw the word illustration. Changing that word to artwork alone restored the full guidance. This version treats a per-item illustration in an asset list as part of the interface. An illustration of an editor, mockup or screenshot still does not qualify. No new visual direction. No change to the generated guidance on the archived festival, workshop, translation or museum briefs.

The untouched shop prompt now receives 1,382 characters versus 743 before. On 21 development checks including that brief, the old route passed 13, an initial adjustment passed 16, and the expanded rule passed 21. These examples informed the implementation. Independent validation remains necessary. Package tests passed 141/141 including two new parameterized methods. A disposable project passed 13 integration briefs and four exclusions. Archived coverage passed 334/334, offline intent 28/28, translation intent 53/54. The preexisting ambiguity of translation notes remains.

Run build.py from this directory, then python -m unittest discover -s release, python stress.py, python coverage.py, python connect.py 202, python cases.py 202 and python integration.py UX-Instinct-v2.17.43-candidate.zip. The workspace contains the required sibling studies. The frozen SHA256 is c665eda8ea7de52b3dfb71475da20610ec17d72cd489d38e87a89bb5c4af255b. Study 203 is a same-brief development retest, separate from the untouched 200 comparison. No installation was changed.
