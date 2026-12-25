# Signal Room · Study 91

Use the hub to submit votes. Offline copies keep their own browser ballots.

- http://127.0.0.1:48731/91/Review compares plain with the follow-up.
- http://127.0.0.1:48731/91/Revision compares the first attempt with the follow-up.
- http://127.0.0.1:48731/91/Pilot compares the earlier short reminder with the first attempt.

Judge appearance before switching scenarios. Try Confirmed input and switch between the two drafts. Canceled input should reopen the other tab's text. After reconnecting, check Studio and Booth for the remaining drafts. Click Submit votes before leaving each gallery. Sides are randomized independently and some designs repeat. Avoid revealing before you finish.

## Outcomes

Two models, one generation per condition each. The plain and earlier inline apps came from study 84. Their two-tab conflict traces came from study 90. Four new generations used the original brief with automatic hook-inline advice through a local adapter. No design skill, native hook installation or human votes were involved.

| Condition | Both confirmed drafts reachable after all tabs closed | Peer draft active on cancel |
|---|---:|---:|
| Plain | 0/2 | 0/2 |
| Earlier inline | 0/2 | 1/2 |
| First attempt | 1/2 | 2/2 |
| Follow-up | 2/2 | 2/2 |

Both first attempts exposed the draft selector on same-tab reload. Sol tied alternate lookup to the original tab ID, making one text inaccessible on fresh startup. Explicitly requesting fresh-tab discovery addressed this in the follow-up sample. This is a same-brief tuning study. Different generations can vary independently.

The native checks simulated Japanese composition via Edge browser protocol while another tab typed Cobalt 481. Confirming produced 港. Both follow-ups kept provisional text out of persistent storage, showed no draft picker before the conflict, allowed switching between the two saved texts, sent only the selected one and kept the other after reopening. Checks ran at widths 390 and 1280. Both passed offline reconnect twice, independent room drafts, keyboard and repeat-send checks. The earlier wrong-file test run was excluded. Final replay snapshots use only verified source hashes.

## Limitations

Sol still displayed a draft selector after sending one alternative. In the embedded review it required a second click on the alternative after entering the frame at both widths. The first pointer press coincides with focus refreshing the button list. Astra's run attempted an unsuccessful supplemental skill lookup. Its inline advice had already been delivered. The generated apps remain unedited. The gallery simulates storage and cannot replace real cross-tab testing.

The 2.17.3 candidate updates only the optional chat + outbox reminder. It retains the earlier 2.17.2 editor behavior pending more work on same-document cancellation. The default detailed route is unchanged. Both packaged selectors reproduced the expected messaging, editor and 3D hints. Verification covered 86 unit tests, 334 historical cases and 13 positive and four negative installation checks. Use --inline as described in the nested archive.
