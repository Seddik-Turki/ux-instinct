# UX Instinct 2.17.96 candidate

[Candidate archive](UX-Instinct-v2.17.96-candidate.zip) · [Initial challenge results](initial-challenge.csv) · [Regression results](challenge.csv)

A read-only parts list can sit beside a working 3D editor. Treat the restriction as local to the reference when the object is explicit. Recognize manual rotation in an otherwise sparse 3D brief. Suppress quoted instructions, passive film descriptions and motor-only movement.

2.17.95 passed 20 of 51 development cases. It missed all 27 mixed cases, passed four ordinary requests and rejected 16 of 20 negative cases. The initial change passed 51/51, then 14/20 on other wording. After refinement, a further challenge scored 19/24. That challenge exposed four new false positives and one remaining missed request. The revised version passed all three sets after tuning. Treat all 95 as regression examples. They no longer measure generalization.

The archive passed 212 tests, 13 integration briefs and four exclusions. Guidance was unchanged across 98 historical brief files, including repeated briefs and the Pendular task. All checks are local. This candidate has no new hosted generation evidence or global installation. Study 382 used frozen 2.17.95.

Rebuild via patch.py and package_candidate.py with Python in UTF-8 mode. Run cases.py original candidate, transfer.py, challenge.py, expanded.py, unittest discovery inside release and integration.py with the archive path. The candidate digest is bf30505c35eb71227adfed9c27c9f8236f4d8e65433ee7dd9e9cba8d5b7369d1.
