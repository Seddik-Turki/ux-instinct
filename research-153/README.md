# Focus in a sandboxed chat editor

A generated app in study 150 sent the first message successfully but left the editor unfocused. In two standalone repetitions Edge reported that the permissions policy blocked focus without user activation. The script replaced its sandboxed iframe after sending and requested focus from the new document. The same app behaved differently inside the review gallery.

A diagnostic copy keeps the original frame and its user interaction. On a matching successful send, replace the textarea, bind listeners on the replacement and restore focus only if the previous field still owned it. Leave the rest of the app and its style unchanged.

Both online and offline repetitions kept Iris 174, both immediate typing tests passed, and both deliberate changes of focus to the care editor succeeded. Browser and keyboard undo, stale-tab protection and offline queue checks passed. This is one repair on one app in Edge. The original score is unchanged. Run repair.py with the neighboring research studies and Playwright. The HTML and hash metadata are diagnostic files only.
