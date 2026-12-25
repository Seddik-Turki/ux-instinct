# UX Instinct 2.18.24 candidate

Local archive SHA-256 54d8753efc8ccc283c43aede3d756c5dfdab1c3d0c1bb45564c952ac85cc0d28. No global installation. This is a reference update for agents that consult the optional checks.

- [Two tabs, one door](http://127.0.0.1:48731/472/Review) and the six follow-up traces in study 472 distinguish a stale write on movement from a stale write on release. The commands reference now checks both events and a close with neither event.
- [Undo after a shared edit](http://127.0.0.1:48731/473/Review) compares equal angles with different edit histories. The new check applies to local Undo for absolute poses.
- [Interrupted work](http://127.0.0.1:48731/470/Review) and [Selection after switching tabs](http://127.0.0.1:48731/471/Review) informed the close-order check in continuity. A visible editor can be correct while a stale tab still overwrites saved text.

pack.py verifies the prior archive and asserts the only changed entries are the two references and version labels in README and INSTALL. Automatic routing and SKILL.md are unchanged. Run python -m unittest discover -s release and python integration.py UX-Instinct-v2.18.24-candidate.zip. All 245 unit tests and disposable installation checks with 13 briefs and four exclusions passed. The 13 per-app integration records matched 2.18.23 excluding timing. The longer optional references cost tokens only when loaded. The frozen generated apps used older versions. There is no hosted benchmark or user preference result for this candidate.
