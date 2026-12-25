# UX Instinct 2.18.19 • candidate

Local evaluation package UX-Instinct-v2.18.19-candidate.zip, SHA-256 79be6c8f98d6b4d289cdcf5c6f9a05ea5070caf82381dada07c648bc3e4863bd. No global installation. Built from 448. Study 449 continues to use the frozen 2.18.18 package.

Adds optional checks based on studies 450–452 and the composer experiment in 445. Test full overlay rectangles during orbit and zoom. Compare a one-pixel drag after a resize with a fixed-width drag. Verify immediate close and reopen against a delayed close. Send a recovered draft and retire exactly the matching revision. commands.md contains the longer procedures. Existing controls and design remain the baseline.

checks.py appends details only if they fit after the existing guidance. It prefers a short reminder when necessary and prioritizes the grip test for object manipulation. A full response can omit all new reminders. This is supplemental guidance. It does not force agents to execute checks.

Reproduce with pack.py. Run python -m unittest discover -s release, stress.py, regress.py, integration.py UX-Instinct-v2.18.19-candidate.zip and activation.py. All 237 unit tests passed. The eight combined-workspace stress cases preserved the tested cues. Inline guidance matched 2.18.18 for 118 historical prompts. The integration suite passed 13 briefs and four exclusions. A separate disposable install verified hook selection and the resulting checks command for a 3D viewer, drag manipulation, chat and document editing, returning 800–1,438 characters. These tests prove routing and packaging only. No new generation score is claimed for this release.
