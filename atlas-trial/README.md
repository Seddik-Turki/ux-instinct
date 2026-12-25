# UX Instinct 2.3 · Twelve-scenario blind trial

[Start blind A/B review](Compare.html) · [Download local review](Local-review.zip) · [Skill package](UX-Instinct-v2.3.zip) · [Installation](release/INSTALL.md)

Start with a task you know well and try the same workflow on both sides. Use the exact brief for the sample records. The 3D exhibit, subtitle editor and marina console are good places to start. You can expand a side or set the viewport width. Vote before revealing, and add a short note about what affected your choice. Import votes accepts the early deck CSV. Export votes before closing. The exported file includes the key.

The standalone deck uses temporary app storage. For real reload tests, extract the local review ZIP and run `python serve.py`. See [local review notes](Local.md). The UI keeps each side hidden until reveal. Someone inspecting the files can see the mapping.

## Open after voting

- [Implementation review](Results.md) summarizes support for 48 checks by model, scenario and repeat.
- [Evidence explorer](Review.html) compares the individual code reviews with observations from Edge. Filter by scenario, model and run.
- [Evaluation protocol](METHOD.md) covers blinding, prompts, activation and limitations.
- [Source review evidence](checks.csv), [browser diagnostics](diagnostics.csv) and [activation checks](activation.csv) are available separately.
- [Evidence archive](Evidence.zip) contains the individual generated outputs, logs, checks, identifiers and reproducibility files.

The automated assessment and your preferences are intentionally separate. All builds here are fresh. No earlier votes or outputs were carried over.
