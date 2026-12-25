# UX Instinct 2.17.40 · Translation and offline chat candidate

The translation brief in round 193 routed to chat and edits with a short fallback. Palabra uses a separate translation field and a chapter conversation. When an agent cannot run local commands, the short fallback leaves out the empty-history and cross-chapter checks.

This candidate recognizes direct writing tasks such as editing a translation, translated passage or target-language text. A request to change a translation deadline, label, invoice or settings does not activate that writing rule. The conversation route also recognizes an offline switch or toggle with exclusions for media, presence, reading and downloads. No change to the visual brief or default user interface is required.

## Results before the app retest

- The broad focused-history check in cases.py rose from 37/54 to 53/54. The remaining mismatch involves revising translation notes. Both versions apply general note editing guidance. The new translation-specific instruction does not fire in that case. The packaged unit test checks the narrower translation instruction.
- The offline route rose from 20/28 to 28/28. All seven historical routing sets held at 334/334. These are synthetic prompt tests used for development.
- The release passed 136 unit tests. A clean temporary install passed the 13 existing briefs and four exclusions and preserved the unrelated fixture hook. installation.py also exercised the installed default and inline modes for three historical prompts. Both removals succeeded. No user project was modified.
- The translation brief now gets 1,388 characters of inline guidance including project-specific history, pending drafts and offline checks. The inline festival and workshop prompts are byte-identical to their previous guidance. The default path still defers to local checks. Use the existing --inline option to reproduce rounds 193 and 195.

## Reproduce

Keep neighboring research folders. Build with build.py, compare cases.py 187 194 and connect.py 187 194, run coverage.py, then run python -m unittest discover -s release. Run integration.py with the candidate zip path, followed by installation.py. The frozen candidate is tested against unchanged generated apps in round 195. Its retest is prompt-specific development evidence. Keep generalization claims for later unseen briefs.
