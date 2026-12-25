# UX Instinct 2.3 · Evaluation protocol

## Scope

This is a comparison of a frozen candidate against no skill on 12 synthetic web app scenarios, using two requested model IDs and three independent generations per condition. Each of the 72 pairs shares a scenario, model and repeat number. A repeat number is a pairing label, not a synchronized random seed. This trial does not compare design skills or measure improvement over v2.2 generated apps.

The prompts and 48 criteria predate the candidate. The developer integrating the research could see both. This makes the set useful for checking expected coverage, but unsuitable for claims of generalization to unseen tasks. The generators received no rubric, labels or opposing output. The code reviewer received no condition, model, pairing or topic labels. The interactive viewer hides the attribution until reveal. Files and vote exports contain the answer key.

## What changed

The catalog grew from 57 to 67 entries. Ten additions cover compatibility and facets, review filtering, time zones, multilingual interfaces, charts, empty states, consent, operation progress, unavailable controls and notification preferences. Existing cards gained optional details for selection, undo, messaging, viewers, uploads, forms, checkout, galleries and editors. Primary advice has priority before optional detail. Each request remains capped at four topics and 1,450 guidance characters. The portable skill contains a field reference drawn from 112 source-text, figure and frame examples. It excludes discovery and description-only records. The full reference is never automatically prefixed.

## Isolation and activation

The source package, exact rubric, task file, prompt hashes and randomized mapping were hashed before generation. Each base input was the same generic output-format instruction followed by one verbatim two-paragraph brief. This specifies single-file HTML, synthetic fixtures and local services. It supplies no target behaviors. Both arms implemented their own data and local simulations. There was no common injected service harness, operation log, fixed browser clock or universal analytics markup. Differences in fixture fidelity are part of the delivered artifacts and can affect scores.

The candidate arm prefixed exactly the output of the packaged UserPromptSubmit selector. No topic or skill name was supplied by the task. The control got the unmodified base request. The CLI used ephemeral sessions in fresh empty directories with user config ignored, read-only mode, low reasoning effort, no requested tools and no design reference. The deterministic prefix approximates an approved hook. It does not measure autonomous discovery by reading SKILL.md. Command-line hook payloads were independently matched to frozen generation hashes. See activation.csv for 67 topic probes, twelve first lines, twelve complete requests, twelve negative cases and twelve paraphrases.

## Measurements

1. **Implementation support.** A separate GPT-6.2 Astra session inspected each HTML source and its four checks in isolation. It returned supported, missing or uncertain per check. The numerator counts only supported checks. All four remain in the denominator. This is a conservative measure of the reviewer's assessment. Paired wins count more supported criteria for the skill, ties count equal totals. The reviewer shares a model family with the generators and may make systematic errors. Reasons can be audited in checks.csv.
2. **Runtime observations.** Edge loaded the pages with network access blocked by routing and a content policy, each in a new context. The initial width and height were 1280 × 800, followed by 375 × 720. The test measured document overflow, tab focus target, page errors and rendered text. Two independent task probes used fresh contexts. The evidence explorer shows each signal with excerpts. The browser exercises test parts of the rubric and do not replace a complete human run. Matching text can yield false positives and unconventional controls can evade selectors. A missing match is not proof of an absent feature. The append-only generation results were never repaired. Browser harness refinements corrected selectors for room labels, prefilled login emails, import wording, booking dates and quote visibility. The affected groups were rerun. Code review ratings remain separate.
3. **Human preference.** The A/B deck captures choices and notes. Persistent storage and history require the loopback version. Vote exports include the mapping, so inspect the CSV after judging. A, B and tie are separate choices. The deck does not seed votes from earlier tasks.

Full behavioral success remains unverified where a rubric requires manual reading, precise geometry, keyboard or OS interaction, logs, simulated time or another step outside the probes. The 48-point manual protocol remains in holdout.md. No source-review score should be reported as that manual score.

## Audit files

The evidence archive includes HTML as inert .html.txt files, the original generated metadata and SHA-256 hashes, reviewer outputs, browser observations and scripts. To reproduce reports in a separate directory, extract the skill ZIP into release and restore the .html extensions after reviewing the content. The saved artifacts permit offline analysis. The generation scripts require hosted access only to create additional builds or reviews. Do not mix a new generation with frozen results. Local review pages use synthetic data only.
