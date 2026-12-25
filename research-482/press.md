### When a shared draft changes during a press

If drafts can sync while Send is held, capture the destination and draft revision when the press starts. If either changes before activation, cancel that send and keep the latest text available for a fresh action. Do not submit on pointerdown. Check the same intent inside an embedded editor and at commit. Keep normal Enter, Space and assistive activation working without requiring a pointer.

Test a held press with an idle peer, then with a peer replacing the draft. Compare the composer and sent copies before release, after release and on reopening. A successful send of one copy can still be wrong if its text changed during the press.
