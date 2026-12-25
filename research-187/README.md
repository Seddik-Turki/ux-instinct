# Programme editor routing · 2.17.39 development candidate

Study 186 used the previously frozen 2.17.38. It recognized the mixed editor and chat workflow but omitted the draft selector and keyboard reorder instructions. This candidate is separate from that blind comparison.

Recognize editing an essay, with or without a modifier, and manual sequencing of films and screenings. Exclude adjacent editing of titles, prompts and comments, purchases, ordering metadata and automatic ordering examples. When an app with chat is requested explicitly, avoid rejecting an essay editor as a request for writing help.

The 51 development prompts rose from 37 passes to 51. The 12 follow-up prompts in verify.py rose from seven to twelve. The 186 hook grows from 1,072 to 1,445 characters. Ten earlier briefs including Waxwing and Limelight stayed identical. 134 unit tests passed, 13 installation prompts and four exclusions passed, and seven historical routing sets retained their prior scores. These small synthetic sets measure wording activation only.

Run build.py, cases.py 184 187, verify.py, coverage.py and integration.py with the local archive. Run unittest discovery inside release. Preserve surrounding folders for comparison.
