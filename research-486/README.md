# Held Send after a focus change

[Try both copies](http://127.0.0.1:48731/486/Review). Choose Replay tests for the two recorded paths, each repeated twice. Use Full screen to preserve practice state or New tab to start independently.

One revised Foldline app cleared the pending Send intent whenever its window lost focus. The browser delivered a trusted click when the pointer was released back on Send. The app ignored it. The copy in guard/ keeps the pending pointer identity on window blur and checks that identity at activation, retaining the existing destination, element, revision and content checks. Cancellation and project switches still clear the intent. No display changes were made.

Both versions blocked a changed draft twice and sent it exactly once on a fresh click. The original missed both unchanged sends after a tab switch. The prototype completed both. Verification exercised click, Space and Enter in each version, full screen, new tabs and replay contents on 390 and 1280 CSS pixel desktop Edge viewports. ballot.py checked submission and retry on an isolated database.

Run derive.py, test.py, then publish.py in a fresh copy with study 483 alongside. Use verify.py against the live hub. This is a matched desktop prototype, not a new model run. Pointer IDs on click require platform support. Touch, speech input and assistive tools need separate testing. Some products may intentionally cancel on focus loss. The specific benchmark expects an actual click on return to send the unchanged draft.
