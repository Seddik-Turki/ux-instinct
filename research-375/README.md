# UX Instinct 2.17.94 candidate

[Candidate archive](UX-Instinct-v2.17.94-candidate.zip) · [Restored draft comparison](http://127.0.0.1:48731/374/Review) · [Previous model benchmark](../research-370/README.md)

For interactive rotating parts, check startup and narrow layouts. When single-line chat accompanies this editor, test Enter and Send separately on unchanged restored drafts. This targets a failure where even a one-character edit concealed a rejected Send. Preserve the earlier rule to clamp only the displayed pose at mechanical limits.

Automatic activation on the original Foldline brief emitted 1,292 characters including both instructions. The longest combined cue is 1,449 of 1,450 characters. The archive passed 209 tests, 13 integration prompts and four exclusions. All 81 historical prompts checked by history.py retained their prior output. No global installation. These are routing and packaging results. Model performance on this revision is unmeasured.

Rebuild with prepare.py, run python -m unittest discover in release, then run history.py and integration.py with the archive path from this directory. SHA-256 f1308c1eea951da2788155e9f51cb505a34eaa3f60fecce610e5a221540477b9.
