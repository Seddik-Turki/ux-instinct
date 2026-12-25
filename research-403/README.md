# Relay · corrected preview

[Open the comparison](http://127.0.0.1:48731/403/Review). This is the interactive delivery for [study 402](../research-402/README.md), using the same generated sources, tests and recordings. It is not an additional model run.

republish.py in study 402 tells nested editor previews that Web Locks are unavailable in this sandbox. The earlier preview exposed an unusable browser interface to one build, which caught the resulting error and kept its draft. The new preview lets the app use its existing local fallback. Native results are unchanged. The linked sandbox is a simulation of shared storage and cannot verify real cross-tab locking.

All eight live previews and all eight independent tabs sent a test message and cleared the input. All eight fullscreen transitions preserved the frame. 33 replay steps per app across two widths passed 528 image, caption and fit checks. Partial submission, updates, persistence, flags, failed requests and retry passed in a separate test database.

One generated app still throws on teardown. The first assisted Astra build calls post on a detached child frame during flush. This was observed eight times during replay QA. See research-402/events403.jsonl. The replay verifier records exceptions separately. The ballot test accepts only this exact known stack. Native close tests passed, but the error could interrupt pending saves on other timings. No original source was edited to hide this defect.
