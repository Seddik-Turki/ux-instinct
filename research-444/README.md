# UX Instinct 2.18.16 · Opening camera candidate

[Candidate ZIP](UX-Instinct-v2.18.16-candidate.zip) · [Camera comparison](http://127.0.0.1:48731/443/Review) · [Evidence and limitations](../research-443/README.md)

One synthetic solar design workspace opened almost edge-on to its second draggable panel. Changing only the default camera azimuth gave that part about eight times the pickable area. This motivates an inline instruction to avoid edge-on starting poses when the agent controls the view. It only applies when the existing angular manipulation guidance includes picking visible geometry. It skips recognized fixed camera directions. A separate reference discusses preserving specified framing and offering visible grips. No unseen model outputs have tested the new instruction yet.

The previous candidate is unchanged. Archive SHA-256 a419e6287790604252a6246723bd5a29679b866c3fd1cafd2ea77cd144dc472d. Run pack.py, regress.py, stress.py, python -m unittest discover -s release, and integration.py with the ZIP path. No global installation.

All 233 tests passed. The default temporary installation passed 13 prompts and four exclusions. A separate inline installation returned the 1,438-character hint in sunyard.txt. All eight stress variants retained the writing, arrows, Escape, Send and applicable outbox, reply and file checks in 1,438–1,450 characters. Eight of 117 historical examples changed, each by seven fewer characters. The camera rule is a heuristic. Explicit camera requests take precedence.
