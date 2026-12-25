# Round 38 · Observations for the next skill revision

Do not apply changes to the frozen run. This file is a research log. Primary tests are defined in protocol.md. The checks below are supplemental.

## Width must not silently change a send binding

Beacon's draft advertises Ctrl or Command plus Enter. The first Sol guided revision uses Enter to send at narrow widths and a line break at wide widths. The draft and the paired control leave Enter as a line break at both widths. A physical keyboard can be used in a narrow browser. Width does not tell us which send action the person expects. Prefer an existing binding on all layouts and retain any explicit product setting. Only choose a default when the product is silent.

The archived [Zulip send-key guide](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/configure-send-message-keys.mdx) describes an explicit choice between send conventions. It is an example of a product where the default is a line break. The local manual reader verified record 201 by digest. No one binding is universal.

The synthetic composition event in keys.py tests a handler guard. It cannot stand in for native IME usage. The Meta key is emulated in Windows Edge. The primary sending probe uses a visible action to avoid conflating delivery with shortcut design.

## Distinguish server state, pending sends and local drafts

A draft retained only in one open tab can disappear on reopen. A single serialized snapshot from an older tab can instead erase a queued message. Test independent records, then close every page and reopen with the same origin. Completed items may remain as history. Check both the pending indicator and the channel contents. Sending two identical messages intentionally must produce two independent operations. See reconnect.py for the supplemental scenario.
