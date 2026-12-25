# UX Instinct 2.17.35 candidate

This candidate adds keyboard movement advice to mixed writing and chat prompts that describe manual sequencing in plain language. Examples include changing track order, adjusting running order and moving slides up or down. It leaves sorting by duration, purchase tracking and read-only explanations alone in the development tests.

The change is limited to the combined writing and chat path. It does not expand the general sortable topic. The Waxwing hook returns 1,447 characters compared with 1,423 for the frozen candidate. The generated apps in study 173 use 2.17.34. No app outcome should be attributed to 2.17.35 yet.

The two new manual-order tests check 22 phrases plus three exclusions. All 128 unit tests passed. Installation and removal passed 13 briefs and 4 exclusions. The seven coverage groups remained unchanged. The two 32-case transfer groups, 24 gallery variants, 32 sorting variants, 16 follow-up prompts and 20 study 171 prompts matched expectations. This is development evidence from synthetic prompts. The tests do not establish visual preference.

Use build.py with the adjacent studies available to reproduce the local archive. The new recognition helper lives in order.txt. The temporary test project restored its original hook.
