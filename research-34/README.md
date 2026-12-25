# Round 34 · Topic selection replay

Open Review.html for the two independent blind comparisons. Assess design first. The task text and CSV reveal controls are separate. Both arms used the same original draft, product brief and reviser. Each version generated one revision per app. Embedded state and locks are simulated. Native offline Edge probes run separately. See Evidence.md for research context.

## After voting

2.12 is a local routing candidate derived from Round 33 misses. This replay uses the two previously failing tasks. Its results cannot establish transfer to new briefs. All 50 package tests passed, including 26 focused prompt cases in one test. The original 2.11.2 was preserved.

Errata used review history and record editing guidance in place of input suggestions and record editing. Immediate undo now restored both text and proposal status, then redo succeeded. Both versions retained the correct second occurrence after adding text and reloading.

Escapement received selection, picking, framing and fullscreen guidance. The prior revision selected slider behavior and omitted picking and selection. Both handle F and orbit. The central hammer tap worked only on the new desktop replay. The original post-resize spring probe failed on both versions. Its teal sample may overlap a selection outline. The additional isolate.py probe compares hidden and visible states and checks five interior samples per part at each size. The new file selected the hammer on just 1 of 5 at each size and the spring on 4 of 5 after a 390-to-920 resize and 2 of 5 after a 1280-to-520 resize. Check the visible dial on initial load. Internal mesh lines obscure it. This candidate needs more work.

Opening pixel drift increased on both tasks. At 390 and 1280 respectively the translation replay moved from 5.873% and 0.044% to 8.770% and 0.440%. The inspector moved from 5.963% and 3.982% to 9.786% and 5.175%. Drift compares each revision with its input draft at a channel threshold above 16. It does not measure preference.

## Reproduction

Keep the sibling folders. Extract UX-Instinct-v2.12.zip to research-34/release with package directly inside. Use Python 3.12, Playwright, Edge and Pillow. Run python audit.py, python review.py and python verify.py. Run python -X utf8 followed by errata.py skill, escapement.py skill, precision.py or isolate.py. Use lab.py with each app name and run drift.py and compare.py. Use a scratch copy to preserve original evidence. The pilot.py generator invokes hosted Codex when asked for a missing trial. Browser tests require no hosted calls.

2.12 SHA-256 is e3ac2e2ce98b0e83f33a021eee6f921a850b52fd4d95839788a14933a0c23413.
