# UX Instinct 2.18.11 candidate

[Replay the observations behind this revision](http://127.0.0.1:48731/421/Review). Those observations used 2.18.7 and the earlier controls. The new build is evaluated separately in 423.

The mixed 3D, writing and conversation route asks the agent to keep the typing history of each edition. A user restores a version, types, undoes typing, undoes restore, redoes restore and finally redoes typing. Both fields must follow the restoration together while draft, thread, selection and object pose stay isolated.

The message check sends one draft and begins a new one. Empty the composer with Undo, try Undo once more and then Redo. Only the new draft may return. The longer verification guide lives in ux-instinct/references/commands.md. The short hook adds five characters to the mixed Lantern case relative to 2.18.10.

The experimental archive SHA-256 is 2cb1bb5e2749b2840fdd0aeaebf05ed6007098826304de9183a123d21e393eec. Run pack.py from this directory, then stress.py and regress.py. Run integration.py with the ZIP path. Run python -m unittest discover from release. All 227 unit tests, 13 installation prompts and four exclusions passed. All eight combinations of replies, offline queues and files retained the requested checks at 1,336 to 1,443 characters. Three of 112 historical study inputs changed, covering two distinct briefs. No account-wide hook or skill was installed.

Keep 2.18.10 as the prior candidate. A test pass here establishes routing and packaging only.
