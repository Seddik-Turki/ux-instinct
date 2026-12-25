# UX Instinct · automatic activation

A project-local Codex experiment and installable companion for interactive web development. Start with [the comparison explorer](Report.html), [the complete result tables](RESULTS.md) or [the per-build CSV](scores.csv).

## Recommendation

Use the [project installer](UX-Instinct-Auto.zip) when automatic behavior matters. It embeds interaction guidance in a marked project instruction block and installs a standalone skill. This trades extra initial context for access without a tool call. Separate skill selection is optional in this configuration. Renaming a skill alone did not make the viewer shortcut reliable.

[Installation and removal](INSTALL.md) cover upgrading, preserving existing instructions and the lighter skill-only option. No global installation is required. The testing harness configured only disposable repositories.

## Findings

Project guidance alongside the two host excerpts passed 42 of 45 dashboard pairs, versus 31 with the hosts alone. A detailed checklist passed 44. Allowing alternate visible save feedback brought those three scores to 45, 35 and 45. No extra host guidance was needed for the solo project condition on this one dashboard. The project setup did not beat a tailored checklist. The previously observed host-only score was 40/45 with different prompt framing. Use the new control for the comparison, and expect variation on new generations.

All ten project-guided viewers passed the F binding check. No host-only viewer did. All 24 editor builds retained frame selection and all eight static controls stayed noninteractive. Across 22 standalone installs the event traces showed no skill read attempts. The project approach is an automatic delivery mechanism and makes no claim of improving native routing. The same-prompt dashboard comparison used about 1,157 more input tokens per build, including overhead. Static pages averaged about 1,024 additional tokens.

## What changed

The original installable single-file package was called `ux-instinct`. The renamed standalone package uses `build-web-interactions`, a task-oriented description, the UX Instinct display name and an explicit implicit-invocation policy. Its guidance body matches the original. The project variant installs that exact same skill and includes its relevant guidance in `AGENTS.md` with a scope statement for interactive web work. The project block uses no test fixtures, selector names or benchmark scores. The project rule always takes up context where included. Its scope tells the agent to leave static pages alone.

## Study design

The main run is 106 fresh Codex CLI sessions on gpt-6.2-sol with low reasoning and the original read-only tool policy, using ephemeral Git projects, a 300-second generation timeout and only local reads permitted in the request. The common prompt removed the earlier ban on reading instructions. It never mentions UX Instinct, the new skill name, the instruction file or a requirement to load a skill. The host excerpts may include their own original source filenames. Model tools and instructions outside this project remain ambient context. No changes were made to the user's global skill catalog.

- **Dashboard** has ten conditions and five randomized blocks. Each block includes the eight earlier types of comparison and two more installations with the same host guidance. In the new run the companion conditions use automatic project context. The supplied hosts are the original pinned extracts. Each comparison between host-only, old, renamed, and project guidance has byte-identical user prompts. The extra checklists are controls. Bare and solo share a prompt without any host excerpts.
- **Media and editor** each have 24 builds. Five host configurations run twice with and without project guidance. The two-host configuration also runs twice each with old and renamed standalone installations. The editor has an existing frame selection handler. A shortcut that interferes with it fails.
- **Static control** has eight builds. Two per installation type test whether unnecessary interaction is added.
- **Outside the 106** are four context probes and three pointer-only experiments. No benchmark prompt contains the project verification label. The separate label check demonstrates context availability. It cannot demonstrate native invocation in the main run.

All 106 completed candidates are graded with the original Chrome fixture logic. Every dashboard also gets the previous supplementary replay. See [the original protocol](../METHOD.md), [the exact condition plan](lock.json), [the generator](trial.py) and [the grader](grade.py). Input and answer digests, installed files and reduced event traces are stored alongside each script. Code files contain only the generated contribution to the common HTML shell. Browser observations are stored under `scores/`. The earlier benchmark remains a historical comparison. Use concurrent controls for the effect estimate.

The primary comparison is project guidance plus two host excerpts versus those same hosts without installation. Positive and exception checks must both pass. A prevented transition may reflect a legitimate confirmation policy. An archive that includes a hidden selection may reflect a different product decision. Avoid applying these scoring conventions to every product. There is no user preference study or evaluation of complete third-party skill workflows here.

## Audit notes

The first preflight guard was overbroad. It rejected the host excerpts' own SKILL.md provenance before those prompts could reach the model. Two unaffected runs completed. Their input hashes match the corrected generator and they were kept. The guard now rejects project instructions and companion names, while allowing the host filenames. See [original preflight](preflight.json) and [active lock](lock.json). No scoring logic or model request changed. The extra pointer experiment had a separate code-fence parsing error. Its original raw outputs were kept and rescored after extraction. The main generator used the correct parser throughout.

Tool events record attempts and recognizable content, not hidden model attention. The pointer experiment explains why a reference can be fragile under this read-only CLI. A blocked read here does not mean another environment would block it. A successful project build does not prove a distinct skill tool was called. The model account did not report dollar charges.

## Reproduction

Run from the parent directory of `activation/` with Python 3.12, uv, Git and an installed Chrome. Restore the original pinned public excerpts first. The reference fetch does not install any external skills. Original licenses apply. Compare digests before generating. The study used Chrome 159.0.8154.59. Browser version checks prevent silently merging new versions with this snapshot.

```sh
python bench/hosts/fetch.py
uv run --with playwright --with tiktoken python activation/analyze.py
python activation/report.py
python activation/test_install.py
```

For fresh model generations use a separate copy without the existing runs, scores and diagnostics output folders. The runner skips completed builds. A fresh run consumes account usage. It requires the same authenticated Codex CLI model. The scorer runs JavaScript in fresh local browser contexts. Inspect unfamiliar code before executing it. To rescore the included candidates only, leave runs intact and use an empty scores directory.

```sh
uv run --with playwright --with tiktoken python activation/trial.py
uv run --with playwright --with tiktoken python activation/grade.py
uv run --with playwright --with tiktoken python activation/probe.py
uv run --with playwright --with tiktoken python activation/router_probe.py
uv run --with playwright --with tiktoken python activation/analyze.py
python activation/report.py
```

The two diagnostics are required for the supplementary report tables. They are separate from the 106-build trial. No authentication details, system instructions or private project code are included in the result package.
