# UX Instinct 2.17.60 candidate

[Local archive](UX-Instinct-v2.17.60-candidate.zip)

The scene router now recognizes an inventory with a preceding scene noun and a spatial attribute, including X/Z. It handles positions mentioned before inventory and avoids several passive or unrelated displays. The rest of the guidance is unchanged. The Footlights cue grew from 830 to 1,245 characters because the keyboard guidance now activates. The exact hooks for Switchyard, Nightjar and Floret stayed unchanged.

All 167 unit tests passed, with 13 installation prompts and four exclusions in a disposable project. The developed examples passed 16/16 intended matches and 40/40 exclusions. The additional 24 prompts used to diagnose 2.17.59 now pass 12 matches and 12 exclusions. Both 2.17.58 and this version passed 45 earlier venue cases. These are development sets. None is a fresh generated-app test of 2.17.60.

Use build.py, python -m unittest discover -s release, integration.py UX-Instinct-v2.17.60-candidate.zip, cases.py 260, challenge.py and venue.py. Keep neighboring archives in place. SHA-256 923ed12eef54a65aa005205d65d68a63b6a88feaa6bea9f58bd2a43f9262bcbd. Uninstalled.
