# UX Instinct 2.6 research ledger

[Download 2.6](UX-Instinct-v2.6.zip) · [Install](release/INSTALL.md) · [Read the evidence and checks](release/ux-instinct/references/evidence.md)

This release extends the design-first 2.5 release. The first screen stays with the design skill. Only matching checks load after the draft. The evidence below comes from downloaded abstracts. The checks are implementation hypotheses. None of these papers tested the agent.

## First review

1. [Designing usable web forms](https://doi.org/10.1145/2556288.2557265) · studyabstracts ca04b0 row 144. The controlled eye-tracking study of 65 people found fewer attempts and faster completion with a bundle of 20 changes. Prioritize correction in one pass and measure attempts. The study does not isolate the benefit of moving focus.
2. [Gender inputs](https://doi.org/10.1145/3411764.3445742) · hcirxiv 0153f0 row 381. A survey of 350 people compared five forms across three contexts. A majority reported discomfort and exclusion with binary choices. Route only when gender is present. Round-trip an existing answer and test omission. Storage checks are an engineering inference.
3. [Undo and erase](https://doi.org/10.1145/1518701.1518804) · hcirxiv 123353 row 266. In a modeling task with 35 people these events helped uncover severe usability problems. Replay failed gestures in synthetic testing. An undo alone does not prove a mistake. Do not add telemetry.
4. [Regional undo](https://doi.org/10.1145/2207676.2208690) · hcirxiv 316234 row 198. Shared large displays made undo scope consequential. Test collateral edits. Avoid prescribing viewport history for a remote team.
5. [Mobile reading](https://doi.org/10.1145/3706599.3720178) · hcirxiv 27392d row 137. The short-story experiment detected no significant differences on comprehension, duration or workload. Keep existing pagination choices. Anchor recovery is a separate engineering check.

## Release

The portable skill and project hook share 73 topics, including six new topics. They defer interaction checks until the visual draft exists. Prompts route to at most four cards within 1,450 characters.

## Evidence selection

The local screen scanned 55,105 HCI rows and 8,044 study rows. After requiring a usable abstract and deduplicating normalized titles, 54,301 distinct titles remained. A title match in eight areas shortlisted 380 candidates. Scoring favored direct user studies, sample information, task outcomes and reported findings. It penalized niche hardware and clinical contexts for this web-focused pass. The score prioritizes inspection only. Keyword matches include false positives and may miss useful research.

The review selected 14 abstracts and eight product manual entries for the release. Priority went to recoverable errors, purchases, shared edits and unread state because the behavior can fail silently and can be checked on synthetic data with little change to the resting design. The reading result provides a counterexample to mandatory pagination. Archived guidance that only redirected to a newer pattern was excluded. The web-form experiment also occurs in the HCI index. Only one copy counts.

## Reproduce

Run python evidence-first/screen.py and python evidence-first/manual_scan.py from the UX Instinct workspace to recreate local shortlists. The source collection stays on the secondary drive. locators.json records row numbers (zero-based) and content digests for the evidence selected. Run python evidence-first/build.py to check the source mappings, rebuild the ZIP and run the tests after extraction. No scraped bodies are distributed.

All 19 automated checks passed on the extracted package. The Codex skill validator also passed. These tests exercise topic selection, context exclusions, prompt limits, installation and local hook output. They do not establish a human preference gain, actual screen reader performance, or autonomous skill discovery across models. The interactive v2.5 pilots remain unchanged. Run new blind comparisons before attributing improvements to this release.
