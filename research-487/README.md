# UX Instinct 2.18.27 candidate

This local archive adds optional checks to commands.md. The automatic guidance, router, library and installer code are byte-identical to 2.18.26. No global installation was made. SHA-256 c18c5867391cb53d6ee5bacb6b1f2d30cb1c3a543d9b304b77b1eafe6144167b.

- [Panel history](http://127.0.0.1:48731/484/Review) checks repeated arrow movement, one Undo and another tab's edit to a different part.
- [Document recovery](http://127.0.0.1:48731/485/Review) changes the second field before Undo and between Undo and Redo, then reopens after both closing orders.
- [Held Send](http://127.0.0.1:48731/486/Review) isolates tab blur from an actual cancellation or a changed draft. The prototype is one app copy. Its code is not installed by the skill.

Run pack.py here with study 482 present. Run python -m unittest discover -s release, integration.py UX-Instinct-v2.18.27-candidate.zip and regress.py. All 248 unit tests passed. Disposable installation passed 13 briefs and four exclusions and restored the original sample hook. All 121 historical automatic prompts matched the prior output exactly. Maximum inline length in that set was 1,449 characters.

The evidence comes from frozen apps and a matched prototype. No model was given this new optional wording in the underlying studies. The archive does not claim new automatic performance gains.
