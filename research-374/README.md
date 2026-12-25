# Can a restored draft actually be sent?

[Try the blind pair](http://127.0.0.1:48731/374/Review)

Open either side in a new tab. Send the message without editing it. Try the other side. The gallery starts both copies from the same locally captured test draft. Screenshots of the separate native Send test use a shorter message.

The first assisted Sol build from study 370 used a different channel ID after reload. A message from a trusted child with an older draft ID was ignored. Editing one character created a fresh revision, hiding the defect.

repair.py changes one validation condition. It retains the source and channel checks and allows sending the current saved chat revision when its ID and text still match. This is a local diagnostic with simulated storage. The original and modified app were each tested on three separate paths.

| After reload | Original | Repair |
|---|---|---|
| Click Send, unchanged | Failed | Passed |
| Press Enter, unchanged | Failed | Passed |
| Edit then click Send | Passed | Passed |

Each success required one message and an empty composer immediately and after a second reload. See observations.json. live.py reproduced the difference in independent tabs. Both sides passed desktop and phone fullscreen checks. The vote test used temporary storage. Results are excluded from the model scores.
