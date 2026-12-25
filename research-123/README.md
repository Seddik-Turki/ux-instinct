# UX Instinct 2.17.21 candidate

Culture Club exposed a routing miss when editing a long field was described as part of a list. The candidate detects editable prose alongside chat, checks for metadata and display-only exclusions, and asks for interleaved undo and redo when both fields are open. It leaves the choice of control and layout to the designer.

The previous router got 15/32 development prompts correct. The revised one got 32/32. On a separate 20 prompts the first revision got 13/20. Following inspection and fixes it got 20/20 on the same examples. Treat those as regression tests. These small English examples measure hook selection only. Clause matching can miss unfamiliar wording or misidentify whether an edit action applies to text.

Both packaged routes produced identical guidance on the five archived prompts checked. Four were unchanged. The new Culture Club cue is 1,201 characters. Package verification passed 113 unit tests, 334 historical checks and 17 isolated installation cases. No active installation was changed.

Run build.py from this folder beside studies 120 and 122. Run validation.py for the regression record. The first validation file remains separate. Historical coverage and isolated installation use the adjacent research workspace. The archive includes the candidate itself. Study 124 is a separate behavioral retest with reused controls.
