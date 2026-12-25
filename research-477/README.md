# UX Instinct 2.18.25 candidate

Local only. Archive SHA-256 e0d41828edb829b8fc2aa761f2d276391382f9749d6fe82e69e45ade019350c6. No global installation or hosted benchmark of this version.

The [composer diagnostic](http://127.0.0.1:48731/476/Review) found that one app cleared the textarea after Send but could bring back the old message on Redo. A fresh composer with its handlers reattached kept the later draft. The inline reminder now names that operation when a combined interactive brief already calls for isolating native history and retiring sent drafts across tabs. Existing reminders cover the matching revision and later edits. Explicit requests for a stable input node take priority. The exclusion uses a phrase match and may miss paraphrases. If the reminder cannot fit in 1,450 characters, the old guidance wins.

Run pack.py from this directory using the frozen 2.18.24 archive. Run python -m unittest discover -s release, stress.py, regress.py and integration.py UX-Instinct-v2.18.25-candidate.zip. All 246 unit tests passed. Hook integration in a disposable project passed 13 briefs and four exclusions. All eight combinations of optional messaging features passed the stress checks. Of 120 historical briefs 11 changed and the maximum was 1,450 characters. The Folio cue has 1,450 characters. The first/ and second/ folders retain superseded experiments that failed regression checks. Use only the top-level archive.

The observed repair concerns browser Undo after a confirmed send. Keep queued sends, newer drafts, failed submissions, focus, composition, placeholder and selection logic separate. The extra words do not establish that a model will implement the behavior.
