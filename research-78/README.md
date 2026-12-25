# Relay · Study 78

Open Review.html before Revision.html. Vote on design before opening the task. Both pages contain two randomized pairs. Open Props and check the message history and composer separately. Try sending the finished draft. Export the two ballots separately. The galleries replay the final state and cannot simulate two live tabs. Some designs recur.

## What happened

A Japanese input method can show みなと while the writer is still deciding how to convert it. In this example they chose 港. A composer that ignores Enter during conversion can still publish the unfinished text to another tab.

Seven of eight archived Relay builds wrote the provisional spelling to localStorage. Five showed it in the second composer and allowed the second tab to send it. In all five it then appeared in reopened message history. Those five included both of the latest Relay revisions. Neither plain version sent the provisional text. One plain version lost the final draft. All results concern an offline simulator. Nothing reached another person.

Review compares plain against the Relay guide from study 66. Revision compares each Relay-guided build against its manually patched counterpart with the same visual design. Each patch kept preedit text local and recovered 港. Each passed a cancellation followed by normal Enter and the study 76 two-tab reconnect test. These are examples of a remedy. The skill preview has not yet been changed and causal or design claims are unwarranted.

## Reproduction and limitations

See protocol.md for the focus confound discarded during the pilot. Native Edge at 1280 CSS pixels received composition through the DevTools protocol. The other tab invoked a visible enabled button via DOM click to avoid stealing focus. This deliberately exercises concurrent use and cannot estimate real-world frequency. Physical keyboards, platform input methods, and other browsers remain untested. The galleries matched the final standalone states at 390 and 1280 pixels. Voting and CSV export passed.

In results.csv, stored means provisional text in localStorage, visible is the second composer, exposed means an attempted send from there, leaked means provisional text in reopened history, final requires the exact confirmed unsent draft, and isolated checks Sound. Control, prior, guided and revised are the original study 66 variants. Fixed denotes a manual patch. Scripts require the earlier local study archives. Both galleries run standalone.
