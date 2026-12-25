# UX Instinct 2.18.17 candidate

Local evaluation archive UX-Instinct-v2.18.17-candidate.zip. SHA-256 905a8953af18dabe0e6f8e3035d6b323bdedc61da61b99a1c92dee7ba8469fa7.

Based on 444 and the two startup failures isolated in 445. scope.py adds a short function-scope instruction to standalone HTML briefs already receiving the interactive geometry and startup cues. It excludes explicit global bindings, inline handlers, modules and several frameworks. changes.md adds reference guidance for startup and stale drafts. Only startup receives a new inline instruction. No visual controls are requested.

Run pack.py to reproduce the archive. Run stress.py for eight combinations of prompt features, regress.py for 117 historical routes, python -m unittest discover -s release for 234 tests and integration.py with the ZIP filename for 13 briefs and four exclusions. All passed. 23 historical cues changed, maximum observed length 1,448 characters. Two earlier tests sharing a filename were preserved by giving the new test its own archive path.

Not globally installed. This version has routing and packaging evidence only. Study 442 uses the older frozen versions. Measure new generations before recommending promotion.
