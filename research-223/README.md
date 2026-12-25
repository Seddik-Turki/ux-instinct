# When a queued message leaves the editor

[Try the pair](http://127.0.0.1:48731/224/Review)

The second assisted Sol Selvage build kept an offline message editable until delivery. The local copy retires the submitted revision when the local outbox write succeeds. The next sentence starts in an empty composer.

Run outbox.py and failure.py with Playwright and Edge. With both immediate typing and a 150 ms pause, the original passed 0/2 at each delay and the copy passed 2/2 at each delay. These runs include reopening and reconnecting.

Use only parent-*.json for write failures. The original fault setup targeted the child window and never failed the real write. Both implementations retained the text after a forced parent storage failure. After retry, a deliberate identical send and reconnect, the copy delivered two messages in 2/2 runs. The original ended up with three in both runs. Local simulated persistence only.
