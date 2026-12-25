# UX Instinct 2.17.52 candidate

[Candidate archive](UX-Instinct-v2.17.52-candidate.zip)

In an offline workspace with prose, chat and quantities, the previous length check could drop the queue handoff instructions. The new branch reserves those checks first and adds guidance for numeric inputs, sorting and delivery status when routed. It applies only to the existing localStorage path with per-project text editors and cross-tab drafts.

pressure.py checks 80 combinations made from five briefs and four optional features. All 80 now keep the explicit enqueue, focus and old input cleanup cues within 1,450 characters. The prior version retained the enqueue cue in 16 and exceeded the cap in 12. These are synthetic variations, including redundant phrases, and cannot predict generation pass rates.

153 unit tests, 334 archived checks, 82 brief variants, 45 venue prompts, 28 offline prompts and 13 integration briefs with four exclusions passed. The translation suite still scores 53/54 on the translation notes ambiguity. The candidate is uninstalled and has not been tested in hosted generations.

Run build.py using the 228 archive, then python -m unittest discover -s release, pressure.py 228 236, coverage.py, matrix.py, venue.py, cases.py 236, connect.py 236 and integration.py UX-Instinct-v2.17.52-candidate.zip.

SHA256 279C607BC6526180CC5AC6DF9BA5779AA7DBA3DCCBCACEEB1BD25EE57C3E9E97
