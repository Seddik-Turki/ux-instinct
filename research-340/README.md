# Mixed 3D editing and messaging · 2.17.83 candidate

[Local package](UX-Instinct-v2.17.83-candidate.zip) · [Interruption study](../research-338/README.md) · [Previous revision](../research-339/README.md)

This revision distinguishes an interactive conversation from an omitted chat feature or a link to an external support page. It retains scene guidance and recognizes sliding or translating scene objects. The correction is limited to the mixed 3D workflow. An earlier local run missed the combined exclusion “no chat or messaging”. earlier.csv preserves that result. The final build tests both terms together and keeps chat when only notifications are excluded.

The development prompts in research-338 produced 20 of 20 mixed matches and zero of 16 false positives across reach.py and holdout.py. In a fresh 16-prompt run through the actual packaged hook, 2.17.81 had four of eight positive matches. This candidate had seven of eight. Neither fired on the eight exclusions. The missed prompt asks for rotating parts, writing technical notes and chatting. Rotation requires testing angular control and pivot behavior before reusing translation advice. This is classification evidence only. No new hosted generation or global installation. The Flytower galleries tested 2.17.80 and 2.17.81.

Run python build.py here against the 339 archive. Then run python -m unittest discover -s release and python integration.py UX-Instinct-v2.17.83-candidate.zip. Results include 196 passing tests, 13 installation briefs and four exclusions. The historical check reported no changes across 81 prompts. Run python fresh.py 336 340 from research-338 for the final prompt set. The local logs preserve the additional regression checks.

SHA-256 7a29417136df814efb90de663e94afd69563c1691eea9fc116b97ead1d2da435.
