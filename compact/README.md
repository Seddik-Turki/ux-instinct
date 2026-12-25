# UX Instinct · automatic guidance under a smaller context budget

[Open the interactive report](Report.html) · [Results tables](RESULTS.md) · [Scores](scores.csv) · [Installation](INSTALL.md)

## Decision

Choose [Lean](lean.md). Its median overhead was 180.5 added input tokens, down from 1,026. Across the same 32 tasks it used 24,329 fewer input plus output tokens, a 3.27% reduction. Lean met the behavioral checks, including 44/45 dashboard pairs alongside host guidance and 45/45 on replay. Micro had smaller instructions but higher total usage and an editor regression.

## Experiment

This is a matched rerun of the original behavioral fixtures. Every task was generated afresh under four local setups. There are 128 builds in 32 matched sets. Each set shares a byte-identical request. No task names UX Instinct or asks to activate it. Each new temporary Git repository receives only the assigned files. The agent receives project instructions in context. This is independent of native tool invocation.

- **None** adds no local instructions or skill.
- **Full** recreates the preceding automatic setup with the [full block](../activation/package/project.md) and its project skill, including metadata.
- **Lean** adds only [143 tokens of project instructions](lean.md).
- **Micro** adds only [80 tokens of project instructions](micro.md).

Both compressed setups remove the installed skill's catalog entry as well as shortening the rules. Their cost differences therefore represent a packaging decision and a text change together. A global copy installed separately can add cost. The direct installer keeps the automatic rules, with no named command or supplementary guides. The original package remains useful when those features are needed.

## Coverage and scoring

Each setup receives five dashboard tasks with UI UX Pro Max and UX Flow material, five without it, ten viewers, ten editors and two static controls. Media and editor tasks each use two repetitions per host context across Pro, Flow, both together, Impeccable and Vercel. Only the original pinned excerpts are supplied. See [host notes](../bench/hosts/README.md). The host conditions are held fixed to isolate overhead. Earlier checklist and unrelated routing arms are outside this comparison.

We reused the previous generation requests, model, read-only policy, frozen checks, per-build budget, fake service with 127 records and supplementary browser replay. Check [the locked schedule](lock.json) and [the original scoring rules](../METHOD.md). The current experiment uses fresh Chrome contexts and the same browser version in each arm. Browser and CLI versions may differ from older experiments. CLI input includes ambient context, cached tokens and all tool turns. Cached input is already in the input total. Total tokens here mean input plus output. Wall time is affected by concurrency. No price is inferred.

The selection rule was frozen before running. Choose the smallest variant matching or beating Full separately for the two dashboard groups, viewer, editor and static checks on passed pairs and core checks, without more hidden archives or repeat-write flags. Report alternate error feedback separately. A behavior pair requires successful action and exception observations. The original test can count a useful alternate alert as missing. The replay can credit it when retry succeeded. The editor check requires that F still frames the selection and the viewer check expects a focused F shortcut. Neither represents every product. The static control checks for unwanted visible actions and F interception.

The 80-token variant caused a concrete regression in [one editor build](runs/editor/both_micro-1.js). Its capture handler intercepted F before the original controller, causing [both shortcut checks to fail](scores/editor/both_micro-1.json). This is a single underlying mistake. Results on five dashboards per group cannot establish statistical equivalence. Do not extrapolate to unrelated tasks, full applications, other models or untested behavior such as real IME composition. No human evaluations were conducted.

## Reproduce

Use Python 3.12, Chrome, Git and uv from the parent of this folder. Restore the pinned third-party excerpts from their original sources before analyzing. Their hashes must match the previous freeze. Preserve original file bytes in the archive. The experiment uses Windows paths in the lock. The compact installer itself only needs Python 3.10 or newer.

```powershell
python bench/hosts/fetch.py
uv run --with playwright --with tiktoken python compact/metrics.py
python compact/report.py
uv run --with playwright --with tiktoken python compact/verify.py
```

A model rerun requires an authenticated Codex CLI supporting the pinned model. It consumes account usage. Use a fresh copy with empty compact/runs and compact/scores directories. Existing outputs are skipped. Inspect code before executing unfamiliar candidates. The grader only serves local fixture pages.

```powershell
uv run --with playwright --with tiktoken python compact/experiment.py
uv run --with playwright --with tiktoken python compact/experiment.py score
```

Use the analysis commands above to recalculate from new scores. The report makes no claim that another generation will yield the same winner.
