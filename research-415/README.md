# Mixed 3D and writing · 2.18.7 candidate

The angle interaction branch in 2.18.6 returned before the writing router could ask for recoverable editions. A studio with a folding model, editorial history and chat therefore received guidance on dragging and drafting but none on recovering revised text.

The local hook now checks the brief for a writing history request before returning angular guidance. It asks for a separate saved copy, archiving the latest draft, undo from either field and retaining the pose and conversation. The Triptych guidance grew from 1,291 to 1,437 characters. The generated product is evaluated separately in study 416.

## Reproduction

Run patch.py, pack.py and regress.py with Python. In release run python -m unittest discover. Run integration.py with the resulting ZIP path in this study directory for the temporary installation test. The archive hash is 76cc1abf701f4ceef570e2950281f959dcd87c4d6f583b375100f65978c5d700.

The package passed 224 unit tests, including 45 targeted examples used during development. The latter include 16 examples that informed revisions, so they do not measure blind transfer. Integration passed 13 positive prompts and four exclusions. Only Triptych changed across 110 historical briefs. This test exercises local hook routing. It does not demonstrate that generated apps implement the advice.

## Known limit

Adding two or more of threaded replies, attachments and offline queueing can still suppress the writing guidance at the length limit. See research-417/stress.py for the reproduction. Treat this package as an experiment.
