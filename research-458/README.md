# UX Instinct 2.18.20 candidate

Local evaluation archive UX-Instinct-v2.18.20-candidate.zip, SHA-256 6b899ea8d8ad02402cf1cf155c002e7214f1b9d23cf0a8345b07714fd71cb7a6. No global installation. Based on 2.18.19 and the interrupted chat composition trials in ../research-457.

The chat checks cover a peer sending during composition, focus and continued typing, Undo and Redo, reopening and intentional repeats. Shared-draft checks apply only when that feature exists. The longer test appears in commands.md. Additional guidance can shorten or disappear if the 1450-character budget is full. No additional controls or visual changes requested.

Run pack.py, python -m unittest discover -s release, stress.py, regress.py, integration.py UX-Instinct-v2.18.20-candidate.zip and activation.py. 239 tests passed. All eight combined cases retained their expected cues. Inline activation text stayed identical for 118 historical briefs. Integration passed 13 briefs and four exclusions. A temporary installation selected the expected checks on four briefs and returned 800 to 1438 characters. The chat case returned 1275 characters including the new test. These are routing and package measurements. Hosted app generation with this version remains unmeasured.
