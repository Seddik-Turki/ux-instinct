# UX Instinct 2.17.91 candidate

Extends 2.17.90 for standalone multi-document prose and chat when the existing guidance already asks to keep editors mounted. Preserve selection and scroll, and skip sizing while hidden. The extra sentence fits within the existing guidance cap or is omitted. Errata used 1,448 characters.

The first test fixture omitted the standalone HTML condition. It exercised the generic route and failed. The corrected fixture tests the intended standalone route. 205 unit tests passed, as did 13 integration briefs and 4 exclusions. The 81 historical comparisons showed no changes. The local repair in research-360 motivates the cue. Its effect on fresh model output remains unmeasured.

Rebuild locally with prepare.py from the frozen 2.17.90 archive. SHA-256 of the candidate archive is 784806c3908d3287742829f3026839be99f28e4bb94184571b5efd39e2fba076. This is a research candidate and has not been installed globally.
