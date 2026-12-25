# UX Instinct review hub

Open http://127.0.0.1:48731/ on this PC. If it is unavailable, double-click Start reviews.cmd. The launcher uses the local Python installation. No login, external hosting or scheduled task is needed.

Select a gallery. Rate design, interaction or both. Submit votes saves every rated pair in that gallery. Ctrl+Enter works when focus is on the review page. While typing inside a demo, use the button. Wait for the green confirmation text. You can change your choices and select Update votes. A new ballot keeps past submissions. The original standalone HTML files have separate browser storage. They remain unchanged.

## View an app by itself

Choose **Full screen A** or **Full screen B** above a live app. This uses browser fullscreen on the existing app. Press Escape to return to the current pair. The selected phone or landscape size is restored. Expand still keeps the review controls on screen.

The adjacent **New tab** button opens just that app in a separate sandboxed tab. It starts from the preview’s initial state. Changes in that tab stay separate from the comparison. Keep the review open to reload the temporary tab. Use the main review to submit votes. If your browser blocks fullscreen, use **New tab**.

## Reading results locally

Run python -X utf8 server.py --results from this folder. Each line is one current submission with UTC time, gallery, revision, trial, model, candidate side, choices, winners and reveal flags. A null choice means unrated. Evaluate blind votes separately from later votes. Candidate means the second app in the original gallery data. For study 89, Review pairs plain with revised, Revision pairs earlier guidance with revised, and Original pairs plain with earlier guidance. Check each study README before interpreting historical arms.

Only a successful submit writes votes to private/votes.sqlite3. Corrections replace that ballot atomically. The private folder is ignored by Git. No screenshots or typed demo content are sent by Submit. There is no web endpoint for reading stored votes. The server binds only to IPv4 loopback. It serves compatible galleries discovered on startup. It does not run at Windows login or wake a Codex session.

Run uv run --offline --with playwright python -X utf8 qa.py with the hub running to test the live catalog and a disposable voting database. Test votes stay outside the live inbox.


## Discovery trials

Only galleries marked for task checks have this second pass. Each person chooses a design before opening the apps. Rate the task on both sides using Done, Stuck or Skip, then vote on interaction. Submit at any point. When all pairs have first-pass answers, opening the instructions locks those answers. The second pass uses separate tasks. Skip means untested. Reveal is available once every pair has a second-pass answer. The answers are self-reported, with no monitoring of typed content. Existing galleries use their original ballot format.

Version 3 of the server stores first and prompted results independently in the task field. Older servers cannot save these extended answers. The page disables submission on older versions and keeps local drafts and CSV backup available.
