# What each browser check measures

The synthetic request names a newsroom, three stories, two editable pieces of copy per story and a chat. It has no shortcut, recovery, duplicate or layout checklist. The assisted arm gets only the frozen automatic inline cue, under the same no-tools condition as before. Study 398 provided the four controls. Study 400 provided the preceding assisted builds. Earlier live galleries remain unchanged.

## Interaction checks

The original probe.py checks typing all three fields before refocusing and undoing the introduction, switching two stories and closing the tab immediately after a final insertion, plus cross-tab Send. audit.py checks output digests and test screenshots. Native tests use offline Edge and separate browser contexts. Recovery is from tab closure, not power loss. Re-entering missing text for Send does not count as recovery.

delivery.py adds two independent contexts per build. In the retry check, a second tab opens after a draft has settled. If missing it is retyped and sharing is marked false. Send there, return to the first tab, wait and blur the composer. Click again only if it still displays the sent text and the button is enabled. Reopen, count copies in the conversation, intentionally type the same text again, send and reload. An unchanged count alone can hide overwritten data. The newer writing check focuses tab two's draft and replaces tab one's text. Only attempt to send the old version if it is still visible in tab two. Inspect the actual text at click where both controls share a document. Count messages and inspect the unsent draft after both changes. Skipping a stale send because the newer version arrived is recorded separately. See delivery.csv. A copy count describes rendered messages in a local simulation, not server delivery guarantees.

unload.py records synthetic localStorage markers as [original text present, newer text present, old copies displayed in first tab, newer text visible in first tab]. Both Astra controls replaced newer storage with old text on the second tab's send. Refreshing the first tab reversed the overwrite. See *.writes.json. That made a message shown as sent disappear while a different tab still had newer edits.

race.py is a separate stress check. Schedule two DOM button clicks on the same draft at one target time in two tabs and record how close the callbacks actually were. Skip a click if disconnected or disabled. Count only trials with both dispatches and report gaps. Results after opening a clean third tab cannot prove that only one write occurred. These programmatic clicks are not user pointer events. Timers in background pages can be delayed. The primary tests use browser input. No raw testing data is transmitted.

Replay exposes the first two additional sequences for the current A/B arms. The prior assisted condition's extra native checks live in research-400/checks. Visual preference and submission data are independent of these functional checks.
