## Interpretation

[Open the comparison](http://127.0.0.1:48731/200/Review) and rate appearance before using Recorded test. Try Leave without saving, Two tabs and Offline Send. Use Submit to save locally.

One synthetic prompt. Two Astra 6.3 and two Sol 6.2 pairs. All four assisted runs received the same 743 characters through hook-inline. The harness applied routing before generation, so this measures prompt routing rather than skill discovery by a stock client. The word illustration suppressed combined editor guidance. The misses remain in these results. No assisted output passed all four transfer routes. One unaided output did. Nobody passed the combined endpoint. Candidate 2.17.43 was developed from this routing miss and is evaluated separately.

## Additional observations

The unfinished test writes chat then description and leaves without pressing Save. Both original drafts were recovered on reopen by one unaided Astra app. It kept a separate saved value and offered Resume unsaved draft. One assisted Sol app explicitly required Save or Cancel before changing products. Its first trace looked like a leak. A visible status notice and the current product confirmed navigation was blocked. The corrected trace records a prompt. Interpret recovery separately from explicit saving.

All four assisted apps preserved the saved description and unsent chat in both tab closing orders. None of the controls did. Two controls also failed in a single tab. For the two controls that did work in one tab, trace.py found the chat marker in storage after returning to the editor. Saving the description removed the chat marker before closing either tab. See writes.json. One initial navigation timeout in the second Sol control occurred before testing and was repeated in isolation.

On one assisted Astra run, typing immediately after Send lost the first letter. Four additional immediate attempts lost it once. Four attempts with a 120 ms delay kept it. The missed key reached the page before focus returned to the composer. See sendtiming.json. This diagnostic did not change the score.

All 2,128 replay rows and 32 live panel sequences matched. Disposable Submit, update, persistence, failure and retry passed. Original outputs were tested in Edge. The preview simulates storage and should be judged separately. The page width sweep does not rule out local clipping. The additional active-state screen found message label warnings on visually hidden labels. Visual preference remains open.
