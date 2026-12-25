# Keeping typing focus after Send

Study 145 supplied two reproducible failures. Each original delivered the first message. After a click on Send and 400 ms, one left focus on the body and one on Send. Pressing Space in the next draft activated the button again. The original event traces remain in 145.

Only the diagnostic copies in this folder changed. In one, return focus to the editor before disabling the button. In the other, transfer focus to the chat frame on click and focus the input only while that frame still has focus. Ignore blur commits from the retired editor during replacement. The latter also addressed older text reappearing during a two-tab edit. These edits were tested together on that copy, so their individual effects are uncertain.

Both copies kept the entire next draft online and offline twice each. Two-tab replacement passed twice each. Keyboard and browser history and queue protection passed on both. These are repairs to individual applications. They do not measure generated builds with the next skill.

Startup captures matched at 390 px on both apps and at 1280 on one. The other desktop pair varied between runs including the original. One replay matched exactly. In the differing replay 27 pixels changed in a 36 by 30 px region of the hero section. The source of that variation is unresolved. No styles were changed.

Run repair.py 0 and repair.py 1, then visual.py, repeat.py, diff.py and bounds.py with the adjacent studies and Playwright Edge. Keep the original study scores unchanged.
