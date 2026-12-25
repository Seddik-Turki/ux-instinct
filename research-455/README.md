# Which draft gets sent?

[Compare plain and assisted](http://127.0.0.1:48731/455/Review) · [Compare revisions](http://127.0.0.1:48731/455/Revision)

In 24 of 24 trials the single visible sent marker matched the draft visible at click time and remained stable after reopening. That alone misses a meaningful difference. In 12 of 16 assisted trials, the second tab's edit had already replaced the original text before the click. The remaining four showed the first draft and reopened with the second available by default.

All eight plain trials sent the first draft. The second draft was absent from the default view on reopening. Two trials had never inherited the first draft. We did not test every alternate recovery route and cannot infer permanent deletion.

See protocol.md, test_send.py, evidence.py and metrics.csv. Each of the 12 unchanged Foldline builds was exercised twice in separate browser contexts. Repeats measure consistency within builds. They do not double the independent sample size. verify.py checked 16 views and 128 replay images per gallery. No preference score is inferred.
