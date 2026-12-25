# UX Instinct 2.17.42 candidate

[Package](UX-Instinct-v2.17.42-candidate.zip) · [Cabinet guidance](example.txt) · [Evidence](../research-197/README.md)

For small standalone native prose and chat editors, keep separate editors mounted per field and project. Scope this to the existing standalone route. Retain native typing, focus, IME and the design-first stage. Existing rich editors retain their own history mechanisms. The change targets two failures from study 197. There are no generation scores for this version yet.

139 unit tests passed. Disposable integration covered 13 briefs and 4 exclusions. Coverage passed 334/334. Connection routing passed 28/28. Translation routing passed 53/54 with the existing broad note rule also recognizing “revise translation notes.” This candidate leaves that ambiguity open. Cabinet and translation cues stay at 1,382 characters. The festival cue shrinks from 1,439 to 1,422. Joinery guidance is identical.

Run build.py beside study 196, then python -m unittest discover -s release and python integration.py UX-Instinct-v2.17.42-candidate.zip. Run coverage.py, cases.py 199 and connect.py 199 for the archived routing checks. Reproduction requires the sibling research directories. No user installation was changed.
