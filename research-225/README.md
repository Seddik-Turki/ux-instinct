# UX Instinct 2.17.50 candidate

[Download](UX-Instinct-v2.17.50-candidate.zip) · [Try the motivating examples](http://127.0.0.1:48731/224/Review)

Two automatic cues changed. Selecting a scene object from the canvas or a row should support small screen-relative arrow movements. A successful local enqueue should clear the submitted draft while delivery is pending. The continuity reference covers existing camera controls, failed writes, retries and deliberate repeats. This builds on the [contrast checks](../research-220/README.md).

149 unit tests, 334 archived cases, 45 venue variants, 28 offline cases and 13 integration briefs with four exclusions passed. The translation suite scored 53/54. Revising translation notes while chatting with proofreaders remains ambiguous. This candidate is uninstalled and has no hosted generation scores. The example changes were applied by hand.

Run build.py with the sibling 220 archive and the original study briefs. Run python -m unittest discover -s release, python coverage.py, python venue.py, python cases.py 225, python connect.py 225 and python integration.py UX-Instinct-v2.17.50-candidate.zip.

SHA256 75E7D93BE68A11B9836B17A37E5B1340D9352CEF87E5E5A88BE047C253714CFF

