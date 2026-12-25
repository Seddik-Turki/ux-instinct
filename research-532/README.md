# UX Instinct 2.18.41 candidate

[Candidate ZIP](UX-Instinct-v2.18.41-candidate.zip) · [Visual review note](note.md) · [Original blind comparison](http://127.0.0.1:48731/530/Review)

The inline chat check asks for a readable message and final draft line at 680 × 360 and a reserved composer row. The earlier instruction to preserve the caret and Send remains. The portable reference discusses the [six local trials](../research-531/README.md) and first-party sources. The optional read-only probe reports an offscreen focused editor or a gap below a draft with the caret at the end. A reviewer still needs to check the actual thread and respect intentional scrolling.

Replaying all eight Selvedge builds from the 2.18.40 trial flagged three offscreen composers and one clipped final line. The four other builds received no new flags. Two of those still lacked a readable thread message above the composer. This is a retrospective diagnostic using cases that informed the code. It cannot predict the behavior of new generations. Nothing in the original apps or the ballot changed.

- probe.py reproduced the four-line rotation in offline Edge. It compared the old and new probes and checked the field value, selection and scroll offsets before and after. validate.py compared flags to recorded screenshot observations and checked the ZIP.
- verify.py compared 130 saved prompts. Six inline messages got six characters shorter, all other lengths and content were unchanged. The same requests activated. The default lookup remained identical. Both hook executables delivered the expected messages on five benchmark briefs.
- All 272 regression tests passed in final.log. The skill passed quick validation. No installation or new hosted generation occurred.
- SHA-256 26abf74edf9df12b675b1a10b2f98be29a23e495a70d359b09d764ab5a261844
