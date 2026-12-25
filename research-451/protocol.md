# Close after typing

Follow-up on all runnable Sunyard originals. For the proposal and for chat separately, insert a first short string, wait 850 ms and confirm the field value. At the start of the field insert a final string, then request an ordinary Edge tab close either immediately after the browser input call returns or after 1,200 ms. Capture a trusted input signal and timestamp without adding a wait or screenshot between the final input and close request. Reopen twice in the same context and inspect both times. Two runs in fresh contexts per field and timing. Record timing and retain any failed diagnostics.

The stricter outcome is both strings surviving exactly once in order on both visits. Flag a timing-sensitive loss only when the corresponding delayed-close trial succeeds. Treat a missing chat UI as unavailable. Distinguish no persistence in either case from a timing effect. This is normal tab closure, not a renderer crash, browser restart or power failure.
