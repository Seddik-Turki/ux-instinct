# A missing press is not a fresh click

[Try the matched comparison](http://127.0.0.1:48731/490/Review). Open Replay tests for the held Send scenarios. Both sides use copies of one frozen Leafpress app. The prototype is excluded from study 488.

The embedded composer stored the draft revision on press. A remote update cleared that record. When the user released, the handler fell back to the current revision and sent the replacement. A failed revision check was effectively turned into a fresh authorization.

derive.py preserves the original file and makes a separate copy. A pointer click now needs a matching press and goes through the app’s existing revision check. The button tracks keyboard activation separately. An activation with click detail zero can still use a fresh revision when there was no key press. These assumptions have only been tested in desktop Edge.

Both idle trials per side sent exactly once. In both changed trials the original sent the replacement on release. The copy kept it as a draft until a fresh explicit click, which sent it once. verify.py checked ordinary clicks, Space and Enter, true fullscreen, fresh independent tabs and replay images at 1280 and 390 CSS pixels. ballot.py exercised a disposable local database. A desktop viewport does not prove mobile or assistive input behavior.

Replay from this folder with study 488 alongside using derive.py, test.py and publish.py in a fresh directory. verify.py expects the local review hub. No model outputs were changed.
