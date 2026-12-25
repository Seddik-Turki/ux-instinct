# UX Instinct 2.17.55 candidate

[Local archive](UX-Instinct-v2.17.55-candidate.zip) · [Floret diagnostic](http://127.0.0.1:48731/241/Review)

Treat “chat room” as a conversation alongside a writing surface. Preserve independent feed requirements. Recognize additional text editors including translation, lyrics and subtitles. Exclude editor profiles, hiring requests, disabled tools and links. A product for writing can request chat even if an essay or script alone would be a content request.

These are development examples. The first 184 routing cases improved from 10/40 to 40/40 applicable prompts and 141/144 to 144/144 exclusions. A second 28-prompt set scored 17/28 previously, 23/28 on the first patch and 28/28 after using those misses for tuning. None of these figures estimates success on new generated apps. The prompts are English and the roles can still be ambiguous.

Local verification passed 161 unit tests, 82 mixed cases, 45 venue cases, 28 offline checks, 13 integration prompts and four exclusions. The known ambiguous translation notes case remains 53/54. Study 242 provides the inherited sibling-save guidance. Build with build.py using the pinned 242 archive. Run python -m unittest discover -s release, editor_cases.py 242 243 and extra.py 242 243.

Uninstalled candidate. SHA-256 B3D37389EDA19DC05D4BFB24F4D9401797936E826424C0C36DAF4D031D44532A
