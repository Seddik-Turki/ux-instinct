# UX Instinct 2.17.26 candidate

The Glasshouse prompt in 139 exposed two independent routing errors in 2.17.25. “For each batch edit” matched bulk editing. A requested botanical illustration elsewhere in the app suppressed guidance for simultaneous editors. Replacing only the record term still missed focused history. Removing the illustration alone still requested bulk checks.

This patch treats an explicit edit to a single batch in a per-record clause separately from selected items. It recognizes artwork requested beside or for an item. It retains exclusions for static depictions and read-only examples. It changes routing only. No global installation changed.

Seven of sixteen targeted routing cases failed before. All sixteen passed afterward, including actual bulk commands and illustration-only exclusions. The same nursery prompt now receives 1,445 characters of guidance. Also passed 118 unit tests, 334 archived checks, 52 previous routes and 17 disposable installation checks. These are development cases. Study 139 measures the earlier version and cannot establish improvement in generated apps for this candidate.

Rebuild in this workspace with patch.py and build.py. Run check.py release/package/route.py new.json, coverage.py and integration.py UX-Instinct-v2.17.26-candidate.zip. Run python -m unittest discover from release. The scripts use the preceding studies and synthetic prompts.
