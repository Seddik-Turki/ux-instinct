# UX Instinct · two-level prototype

[Open the comparison](Report.html) · [Read the tables](RESULTS.md) · [Install](release/INSTALL.md) · [Inspect the library](release/package/library.json)

## Findings

Routed matched Lean on the original checks (171/172) and improved the new checks from 15/24 to 24/24. All nine gains came from chat and autocomplete. The full library passed 196/196. Routed passed 195/196. The one strict miss displayed a retry message outside the expected status region. A separate replay confirmed visible feedback and preserved input. That does not establish equivalent screen reader behavior.

Mean guidance fell from 661 tokens for the whole library to 72.5 routed. Across all 44 matched builds, routing saved 18,992 total tokens versus full delivery (1.96%). It used 6,172 more total tokens than Lean (0.65%) because generated responses were longer. These measurements support selective delivery for broader coverage. They do not establish lower total cost than Lean.

## What changes when you add knowledge?

1. A local selector reads the request. On a relevant UI task it supplies a 26-token core about respecting existing controls, identifying competing actions and testing with synthetic data. An unrelated or explicitly static task can receive zero guidance.
2. The selector ranks English patterns by match count and then first mention. It supplies up to three topic cards. If all three full cards would exceed 740 characters, it switches to shorter versions. It reads the local library itself, so the agent needs no extra model or file-read turn for retrieval.

For example, a 3D viewer gets the media card. F toggles fullscreen when the viewer has focus. Typing, composition, held keys and existing editor shortcuts are protected. Browser fullscreen changes update the button. An editor can reserve F for framing.

Seven topics have behavioral probes in this run. They cover navigation, edits, media, chat, dialogs, tabs and suggestions. The other nine have routing tests only. They cover uploads, sorting, galleries, calendars, checkout, menus, zoom, toasts and authentication. Review the text and short version together when extending the library.

## Study design

Each setup gets 32 original and 12 new builds. The original set repeats a dashboard five times each with and without two design references. Editor and viewer each run twice under five reference configurations. The static page runs twice. New widgets run three times each without host references. Each pair requires both conditions in one build. Pairs share builds and prompts, so the denominators do not represent independent users. See [host provenance](../bench/hosts/README.md) and [build records](scores.csv).

- Lean uses a 143-token project AGENTS.md block in a fresh repository.
- All prefixes the same core and all full cards on every request.
- Routed automatically prefixes the selected text. No request asks to invoke UX Instinct. Full versus routed isolates text selection more cleanly than Lean versus routed because Lean also differs in delivery.
- Hosted Codex gpt-6.2-sol at low reasoning effort generated scripts in ephemeral read-only sessions. Chrome ran the checks without a repair turn. The release adds phrase aliases and compressed fallbacks after the experiment. The verifier checks identical generated input for every benchmark request. It does not show how the new fallbacks affect model quality.
- The local installer test calls the configured hook with simulated events. The hosted comparison tests the automatic prefix path. Native delivery in a trusted Codex project remains unmeasured.
- Guidance counts estimate the text alone with o200k_base. Usage includes system instructions, task prompts, references and output. Cached input is already counted. Timings include concurrent execution.
- Short English fixtures favor explicit widget names. For instance, the HTML identifier draft routes chat to the edits card too. Negations, lengthy requests, embedding code before the brief and ambiguous words can misroute. Composition is synthetic. The city click replay tests a visible button when present. The raw click test targets the list item. Neither replay alters primary scores.
- The growth test pads the local catalog with nonmatching patterns. It tests token isolation and lookup time, not competition among related rules. The 560 triples use one known phrase per topic. Test natural paraphrases and conflicting rules before expanding again.

## When automatic activation fails

A deliberately tricky set scored [13/24 before refinement](BEFORE.md) and [24/24 after tuning](CHALLENGE.md). The second result is a regression check. On [24 additional prompts](HOLDOUT.md), the fixed release found the exact topics for 10/12 UI requests and correctly skipped 6/12 non-UI requests. It missed an unsent conversation message and an indirect request for a drag alternative. A chat summary, a migration and other requests containing widget names still triggered advice. Use this prototype in UI-focused projects. The best next experiment is an intent check that can distinguish implementing a control from discussing it.

Run python layered/challenge.py and python layered/holdout.py to repeat these two local checks on the release. The original BEFORE.md is a preserved observation.

## Reproduce from the study root

Use Windows, Python 3.10+, Chrome, Git, and the playwright, tiktoken and pyyaml Python packages. The public reference excerpts are omitted. Fetch them from pinned revisions before validating hashes. Keep original line endings. The HTML and CSV work offline without setup.

    python bench/hosts/fetch.py
    python layered/release/test_router.py
    python layered/metrics.py
    python layered/report.py

To regenerate the release from preserved sources or remeasure selection timing, run python layered/build.py then python layered/scale.py. The test target is release/test_router.py. The frozen experimental copy lacks the short fallback and newer aliases.

For fresh generations use a separate extracted copy without layered/runs and layered/scores. The generation commands require an authenticated Codex CLI with model access and consume hosted usage. Existing outputs are skipped. Review generated JavaScript before local execution and use an isolated environment.

    python layered/study.py
    python layered/expanded.py
    python layered/study.py score
    python layered/expanded.py score
    python layered/replay.py
    python layered/metrics.py
    python layered/report.py

The scripts preserve the original plans in freeze.json and extension.json. The study package includes the prior fixture sources to verify hashes. The small installer package needs none of the research files.
