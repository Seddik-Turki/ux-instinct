# UX Instinct

[v2.5 design-first candidate](design-first/README.md) · [Try the interactive comparisons](design-first/Compare.html) · [Install v2.5](design-first/release/INSTALL.md)

[v2.4 messaging and 3D trials](field24/README.md) · [Compare 48 pairs](field24/Compare.html) · [Install v2.4](field24/release/INSTALL.md)

[v2.3 blind trial](atlas-trial/README.md) · [Compare 72 pairs](atlas-trial/Compare.html) · [Install v2.3](atlas-trial/release/INSTALL.md) · [Research atlas](research-atlas/index.html)

[Undo and bulk actions](instinct2/README.md) · [Blind A/B playground](instinct2/Compare.html) · [Install v2.1](instinct2/release/INSTALL.md)

[Feature-only trials](instinct/README.md) · [Compare 48 apps](instinct/Compare.html) · [Full local review](instinct/Local-review.zip)

[Blind benchmark](blind/README.md) · [Inspect 96 builds](blind/Report.html) · [Follow-up probes](blind/EXPLORATORY.md)

[Four-app trials](cross/README.md) · [Compare 60 builds](cross/Compare.html) · [Install the latest skill](cross/release/INSTALL.md)

[Dashboard edition](field/README.md) · [Compare real screens](field/Before-After.html) · [Install the 51-topic edition](field/release/INSTALL.md)

[50-topic prototype](fifty/README.md) · [Browser study](fifty/Report.html) · [Interaction catalog](fifty/release/SOURCES.md) · [Install](fifty/release/INSTALL.md)

[Two-level prototype](layered/README.md) · [Interactive benchmark](layered/Report.html) · [Installation](layered/release/INSTALL.md)

> Teach AI agents how users intuitively expect software to behave, even when those behaviors were never explicitly requested.

A companion for building and reviewing interactive web apps. Keep your design skill. Add a second question to every important action. **When would that same action be a mistake?**

In a media viewer, try F to expand the view. Now type “forest” into search. In a 3D editor, F may already frame the selection. The owner of that key changes with the task.

## Compact automatic setup

[Lean installer](compact/UX-Instinct-Compact.zip) · [Comparison explorer](compact/Report.html) · [Study notes](compact/README.md)

Lean is the recommended rules-only setup. It saved 82.4% of median added input and 3.27% of total input plus output tokens over the full installation in the 128-build test. The full release below also installs a separately invokable skill.

## Automatic project setup

[Automatic activation study](activation/README.md) · [Interactive comparison](activation/Report.html) · [Project installer](activation/UX-Instinct-Auto.zip)

For normal prompts without a skill name, use the project setup in a test repository. It includes the interaction guidance in a removable AGENTS.md section. The renamed skill alone is a separate experimental condition. The project installer checks for an earlier installation before writing. The original release and explicit-prompt benchmark follow below.

## Original single-file release

Extract [ux-instinct.zip](ux-instinct.zip) into the project's `.agents/skills/` directory so the resulting file is `.agents/skills/ux-instinct/SKILL.md`. Open a fresh session. In Codex, explicitly mention the skill beside your usual frontend skill.

```text
Use $ux-instinct with my existing UI skill to implement an operations dashboard.
Keep the design and existing shortcuts. Check what happens when someone
changes filters, leaves a draft or retries a save. Tell me what you verified.
```

For review only, ask for findings without edits. The [modular source](skills/ux-instinct/SKILL.md) loads one field guide at a time. The zip embeds both in the skill to avoid relying on additional reads. Install one version. No project-wide instructions, package installation or runtime network service are needed by the skill itself. The skill does not grant permission to change real data.

## Evidence

Open [the browser report](Report.html), [frozen results](RESULTS.md), [per-build CSV](results.csv) or [benchmark notes](METHOD.md). The test fixtures use synthetic records and isolated browser contexts. The guided comparison measures the contribution of prompts on fixed screens. Native skill discovery is a separate, small diagnostic. User preference, real-world error rates and compatibility across runtimes remain open questions.

## What we measured

Adding the companion to two host excerpts raised the dashboard score from 40/45 to 43/45. The change came from how selection behaves after filters change. A detailed checklist scored 45/45. In a [replay](REPLAY.md) allowing alternate error locations, the companion and checklist tied. Across five contexts, all ten directly guided media viewers passed the focused F shortcut test and none of ten host-only viewers did. The editor control preserved its existing binding in both groups. Explicitly name the single-file skill. In the small installation probe, automatic use missed the shortcut.

## Reproduce

Use Python 3.12, uv, a working Chrome installation and Git. Model reruns also require an authenticated Codex CLI supporting the pinned model. Fetch the third-party excerpts locally before using the analysis tools. Original licenses apply. The archive excludes the generated excerpt files. [Pinned sources and extraction details](bench/hosts/README.md).

```sh
python bench/hosts/fetch.py
uv run --with playwright --with tiktoken python summarize.py
python secondary.py
python bundle.py
python report.py
```

Use a fresh copy for reruns. Scripts resume at missing outputs. Preserve the original results in a separate directory. To rescore supplied JavaScript, use an empty scores directory and inspect the candidates first. Only run trusted scripts. To regenerate model outputs use empty results and scores directories. These last commands consume account usage and can take considerable time.

```sh
uv run --with playwright --with tiktoken python bench/run.py
uv run --with playwright --with tiktoken python bench/run.py transfer-plan.json
uv run --with playwright python score.py 0 dashboard viewer editor landing
uv run --with playwright python audit.py
uv run --with playwright --with tiktoken python summarize.py
```

The zero tells the scorer to finish after one pass through existing builds. Native probes use `native.py` and `inline_trial.py` with the same Python packages. Each needs an empty output directory for a fresh run. Browser versions that differ from this snapshot require an explicit version update in the summary verifier. Frozen file hashes are byte-sensitive. Use the supplied zip to preserve line endings.

## Contribute an expectation

Describe the product, what you tried, the result you expected, the result you observed, and a nearby case where that expectation should change. Include anonymized reproduction steps and a source or product precedent when available. Never include credentials or private customer data.






