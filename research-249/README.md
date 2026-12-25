# A second draft during reconnect

[Compare eight pairs](http://127.0.0.1:48731/249/Review) · [Protocol](protocol.md) · [Observations](results.csv)

Floret and Nightjar used Astra 6.3 and Sol 6.2, two generations per condition per prompt and model. These are the original HTML files from studies 234 and 244 with their original routing and skill versions 2.17.51 and 2.17.55. Testing each twice in two conditions gives 64 observations of 16 apps. Repetition checks consistency within one app.

In each condition all eight assisted apps and zero controls recovered the private second draft on both runs after both tabs closed. Every build showed one message without a queue label after reopening and kept both markers out of the other project. In the tab-switch test all eight controls still showed the private draft and a stale queue in the writer tab. After closing the writer first, that draft disappeared. Saving a visible draft and reconciling an outbox are separate checks.

Browser Back restored a frozen document in 10/16 control and 11/16 assisted trials. The other 11 trials loaded fresh documents. Three controls and four assisted builds had verified suspension in both runs. The recovery split held for both paths. Only pass in results.csv requires verified suspension in the Back condition. Recovered accepts either path. This is a local simulation of reconnect, with no server-delivery claim.

Run run.py 234 show and run.py 244 show with the modes listed in inspect_runs.py. Existing trials are skipped. Seven original iframe reads timed out after Back and are archived as .initial. The replacement observations used same-origin DOM reads for a resumed child document. The gallery uses sandboxed previews. Run inspect_runs.py, export.py for each study, compare.py, check_sequence.py, live.py for each study and ballot_test.py. Checks covered 1024 replay rows, typing into 32 live panes and submission with retry using a disposable server. No design preference was inferred.
