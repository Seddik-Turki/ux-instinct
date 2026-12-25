# Relay · Study 76

Open Review.html and vote on design before opening the task. Compare Props and Sound. The replay uses isolated storage seeded from the final states of two-tab tests. It cannot reproduce simultaneous typing. Each pair compares plain with the Relay guide from study 66. The builds predate 2.16.3. No new generation or user votes.

At 1280 CSS pixels in Edge, tab A tried to send Cedar 418 offline. Tab B typed Willow 792 and put the caret after Willow. A reconnected, then B inserted a period. After both tabs closed, a new tab checked for one visible Cedar and an unsent Willow. 792 in Props, with neither in Sound.

All six guided builds across three guide revisions retained both. Plain Sol retained the draft but lost Cedar. Plain Astra disabled offline submission and lost the draft on reopening. Of seven builds accepting submission, six restored both. All eight retained the live caret. Results show local simulated history only. The timing was sequential, with typing after reconnect settled.

In results.csv, control is plain, prior is the original compact guide, guided is the Folio revision and revised is the Relay revision. Position checks the selection before typing. Exact checks the reopened draft. Once counts the visible message. Private checks for Willow in the visible history. Isolated checks Sound. The replay matched standalone counts and drafts at 390 and 1280 pixels. Voting, reload and CSV export passed. Scripts depend on earlier local study archives.
