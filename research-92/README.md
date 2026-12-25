# Cuehouse · Study 92

Use http://127.0.0.1:48731/92/Review for Submit votes. The offline copy supports local ballots and CSV. Vote on the fresh screen first. Changing the saved state resets both panels. Each pair has one ballot across all scenarios.

## What to try

Choose After redo and open Glass Garden. The Rose 235 draft was entered only in Moon Hotel. For the live sequence, start fresh, open Moon Hotel, insert Lilac 628 in notes and then Rose 235 in chat. Switch to Glass Garden, focus notes, press Ctrl+Z, focus chat and press Ctrl+Shift+Z. Check the recipient before sending. The gallery is a local simulation.

Check the two interrupted typing states in Moon Hotel. Committed notes start with Draft 731 and the composer contains Call 943. Unconfirmed みなと should be absent. In After reconnect attempt check for Raven 842 once in Moon Hotel, with Amber 245 unsent there and Pine 826 in Glass Garden.

## What happened

Four new apps used the same previously unseen brief. One control and one automatically guided generation ran on each of gpt-6.2-astra and gpt-6.1-sol. The 2.17.3 candidate selected outbox, versions and chat. Detailed command execution failed for both models. Both received the fallback, which addressed chat composition but left out editor undo. No manual correction or new design instructions were supplied.

In all four apps the older text appeared twice in a single draft after redo, persisted in the wrong production and could be sent there by explicitly pressing Send. No messages left the offline browser. A bare Edge test reproduced the behavior when changing the same textarea's value to an empty string. Replacing or separating the fields prevented this in the minimal example. Native Edge undo also traversed two different fields by edit time. A failed independent undo test alone is not evidence of app-specific data loss.

Both guided apps kept unconfirmed text out of both saved fields. Both controls stored it. All four restored committed notes and separate drafts in the ordinary switching test. The Sol control immediately reverted its connectivity switch to Online for both pointer and keyboard attempts. Its queue test is unscored. The three eligible apps showed one test message after two reconnect attempts. Enter bindings varied and are recorded as observations.

Mobile and desktop gallery checks compared after-redo and reconnect snapshots against native readings and checked both interrupted states. No human preference data are implied. The transfer test counts occurrences inside the log, so two marker occurrences in one message do not mean two sends.

## Follow-up

experimental.txt is an untested combined reminder. Its selector left 203 earlier prompts unchanged and activated on three mixed examples. It has not been used to generate the four apps. The frozen candidate remains unchanged. The minimal Edge test requires Python, Playwright and Edge.
