# Experimental routing for constrained motion · 2.18.0

The 2.17.99 inline hook returned generic instructions for Folio despite an opening angle, spine and direct cover manipulation. The candidate looks for an actual constrained action using a joint, explicit angular setting or nearby travel range. The 1,291-character guidance itself is unchanged from 391. The assisted response in 392 got 538 characters and no tool access. The 394 follow-up uses the revised trigger on the identical brief.

## Evidence

The first change passed 42/44 development prompts. The next wording set passed 24/32 on first exposure and exposed seven false positives. The subsequent set passed 18/24 before the next refinement. See initial.csv, first-unseen.csv and first/final-set.csv. These 100 prompts have now influenced the implementation and are regression cases. All pass, with 95 prior angular checks and 100 older brief files unchanged. The frozen package passes 219 unit tests plus 13 integration briefs and four exclusions.

The post-freeze test sealed.py scored 8/10 intended manual actions and 6/10 exclusions vs 0/10 and 10/10 for 2.17.99. This is an experimental sensitivity tradeoff. The fixed rule still confuses nearby unrelated rotations, forbidden actions, viewpoint movement and descriptive illustration. Misses include physical map folding and an indirect description of range. Do not treat the development sample as held-out evidence.

Reproduce with patch.py, cases2.py, unseen.py, final_set.py, regress.py, pack.py and sealed.py, then unittest discovery from release and integration.py with the archive path. Candidate digest 56d83d9efed6d35a37dc5992fb2c33fcc0f14b506b6f23afab06a3c09fceae0a. No global installation.
