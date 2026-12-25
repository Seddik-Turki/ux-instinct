# UX Instinct · 50-topic study

[Interactive report](Report.html) · [Interaction catalog](release/SOURCES.md) · [Install](release/INSTALL.md) · [Results](RESULTS.md) · [Activation](ACTIVATION.md) · [Build data](scores.csv)

## Main finding

Across two runs of each of 50 small UI requests, the guided group passed 300/300 corrected checks versus 207/300 without guidance. Both completed the requested feature in 100/100 builds. The remaining checks test behavior and edge cases. The guided group improved 35 topics, tied 15 and declined on none. Average guidance was 61.5 tokens. Mean total reported usage rose 1.63%, including longer generated scripts.

This is a coverage test of the chosen rules. The same author designed rules and probes around the same friction. The model saw the ordinary feature request and a small HTML fixture, without the test scripts. Passing one scenario twice does not validate a whole topic, production readiness or accessibility conformance. Some prompts explicitly request part of the measured behavior. A few checks enforce a specific design choice, such as removing a tag on Backspace or retaining quantities on reload. Alternatives can be valid. Each public issue is a lead, not a frequency estimate or evidence that a bug remains open. The reports cover general software, not exclusively AI-generated sites.

## Activation

The local selector checks English intent, then ranks patterns by matches and position. It delivers a small shared instruction and up to four cards, bounded at 1,450 characters. No retrieval model call is needed. The installed command was exercised on synthetic hook events. Hosted builds received automatic prefixing through the same selector. Native delivery in an approved Codex project remains unmeasured.

The earlier 48 prompts and 60 development requests informed tuning. Two old auth labels predate a separate OTP topic, so extra relevant guidance still counts as an exact-match miss. All 50 named benchmark tasks selected the intended single card. On a separate 50-prompt diagnostic written after the last routing changes, the new version matched 21/25 UI requests exactly and skipped 20/25 unrelated requests. The earlier version scored 12/25 and 16/25. The broader library partly explains higher UI coverage. Indirect phrasing and unrelated maintenance requests are the largest remaining issues. These author-written counts do not predict live traffic.

## Method

Hosted gpt-6.2-sol with low reasoning effort produced one script per fresh disposable read-only Codex session. The first batch ran bare then routed. The repeat interleaved both with a fixed shuffle. No feedback or repairs went to the model. Intent exclusions were refined between rounds. The release reproduces the exact sent text for every build, verified against hashes. The 16-topic edition was compared locally for activation only. Both browser rounds use the same 50 requests, no external design skills and no full-library arm.

Chrome ran each probe in a fresh context with external requests blocked. The harness substitutes local media playback, network operations and clipboard responses. Some input events are synthetic. It does not test actual touch devices, native IME, assistive technology, long workflows or mixed-feature interactions. The initial scores and reasons for correcting three probes are in RESULTS.md. The same corrected checks apply to both groups. All raw generated scripts are included in the research archive only.

## Reproduction

From this directory use Python 3.10+, Chrome, Git and the Python packages playwright and tiktoken. The report and CSV open offline. The following commands reuse existing records and verify request and answer hashes.

    python build.py
    python release/test_router.py
    python activate.py
    python report.py
    python verify.py

For new generations use a separate clean copy without runs, scores and checked. The first three commands require authenticated Codex CLI and consume hosted usage. Review output before executing generated scripts in an isolated environment. Existing outputs are skipped. To replay just the browser probes use a separate copy without scores and checked and start at score.py.

    python generate.py bare 5
    python generate.py routed 5
    python generate.py repeat 6
    python score.py bare routed
    python recheck.py bare routed bare2 routed2
    python report.py

Edit rules.txt and router.in then rebuild. Keep requests.json, fixtures, friction notes and source mappings in sync. Review failed cases individually before changing a rule.
