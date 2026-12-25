# Kiln follow-up · interruptions

[Original blind gallery](http://127.0.0.1:48731/303/Review) · [Two-message repair](http://127.0.0.1:48731/311/Review) · [Results](results.csv)

These are additional tests of the eight existing study 303 apps in Edge. The unit of comparison remains four apps per arm.

- In cancel.py, begin composition in one tab, enter Hazel 527 in another and cancel composition. All eight assisted field trials immediately adopted the peer edit and retained it on fresh open. Zero of eight controls did both. All four control descriptions showed the peer edit after reopening. None of the four control chat drafts did. The simulated composition end is untrusted. This is a browser simulation, not a physical IME test.
- In interrupt.py, select the other version from a stored conflict. Close the tab 380 ms later with or without a further edit, without explicit Save or Send. In all 16 eligible trials, reopening returned the chosen version and both alternatives remained accessible.
- In after_send.py, send the alternative, type Cotton 891 without clicking, undo twice and redo twice, then reopen. Repeat using browser editing commands instead of shortcuts. Three assisted apps passed both methods. A fourth silently loaded Birch 416 so the new typing extended that text. The sent draft itself did not reappear.

Controls had no competing draft selector. We excluded those ineligible cases from the latter two tests. Run audit.py to check original hashes and summarize the reports. The separate repair demonstrates the consequence of sending the next message.
