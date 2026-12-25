# Cuehouse · Offline send follow-up

[Plain vs revised](http://127.0.0.1:48731/104/Review) · [Previous vs revised](http://127.0.0.1:48731/104/Revision)

Rate appearance first. Then choose One draft or Two intentional sends. The panels replay final browser storage from each test. See each caption for what actually ran. Submit votes on the local site. The separate HTML files work offline with local ballots only.

## What happened

Both revised apps showed one copy after a shared draft was queued in one tab and the other tab checked for a retry. Neither offered another send. Both allowed the user to reopen the app and intentionally queue identical text a second time. After reconnecting and reopening there were two copies, no restored draft and no copies in the other room.

The earlier Astra build also handled both cases. Earlier Sol could not reopen the draft in another tab, so only the first send ran. It passed deliberate repeat. Plain Astra still offered a retry from stale text in the second tab. It ultimately showed one copy, which does not prove a real server received just one request. It passed intentional repeat. Plain Sol could not enter offline mode by click or Space. Its change handler saves notes, which refreshes the switch from the old state before reading the new value. Both probes stopped there. First attempts are preserved.

The tests counted visible messages after reconnect and room switching, with localStorage as a simulated backend. All six files come from previous studies, one per model and arm. No new model calls. The site uses the same synthetic demos. The 48 panel checks span two galleries, two widths, both sides, two models and three states. Submission was exercised with an isolated database.

Run repeat.py via run.py from research-101 with control, bound or durable. Run review104.py and qa.py per page from this folder. Requires sibling studies, Edge and Playwright.
