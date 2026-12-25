# UX Instinct 2.18.21 candidate

[Wheel study](http://127.0.0.1:48731/460/Review) · [Writing study](http://127.0.0.1:48731/459/Review) · [Interrupted composition](http://127.0.0.1:48731/457/Review)

Local archive UX-Instinct-v2.18.21-candidate.zip, SHA-256 11bd23c6c1e2280f4ee90395cda7e116bf025f249cd0ee244f87b9c3fe8c6eca. No global installation. Includes the 2.18.20 composition checks. See ../research-458/README.md for those results.

Adds a focused wheel zoom cue for inline guidance that already identifies visible geometry and separate orbit, when the brief mentions orbit and does not match the exclusions in checks.py. Full guidance on bounds, page scroll, drag interactions and modifiers is in commands.md. Tight prompts can shorten or omit the cue. This is a targeted experiment. Explicit constraints always take priority. A keyword guard can miss paraphrases or exclude unrelated mentions. Normal two-stage routing keeps its existing general camera guidance.

Run pack.py, python -m unittest discover -s release, stress.py, regress.py, integration.py UX-Instinct-v2.18.21-candidate.zip, activation.py and inline.py. 241 unit tests passed. All eight combined cases kept the tested interaction cues within 1450 characters. 20 of 118 historical inline outputs changed. Integration passed 13 briefs and four exclusions. On a disposable install, the general hook routed all four examples correctly. The inline hook for 414 and 449 returned 1444 characters including wheel zoom, excluding that cue for six explicit constraints.

No hosted generation scores or human design preferences are established for this candidate. For the next independent generation test, compare zoom after deliberate focus with scrolling outside the viewer, inspect header overlap while zoomed and verify drag, history and chat behavior still hold.
