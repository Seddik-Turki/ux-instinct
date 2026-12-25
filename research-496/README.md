# Reset native history when a sent draft clears

[Local candidate 2.18.30](UX-Instinct-v2.18.30-candidate.zip) · SHA-256 e7023f72bc3ddfde4761568bdddf1a5b640278769a6c794464334de39c77c8a9

Switchboard exposed a failure after Send. Entering the next message in one operation, undoing twice and redoing could restore the first message twice and persist it as the new draft. This differs from ordinary per-character Undo. Count actual sent text reappearing separately.

The candidate adds 189 characters to the focused shared-draft route when space allows. It asks for a fresh textarea on confirmed clear and for handlers and focus to survive the change. The optional commands reference includes failed sends and pending input. Pointer and keyboard guidance retain priority. Exclusions are phrase matches, so unusual briefs can be misclassified. A custom editor may need its own history API. A remount that discards newer typing is a failure.

Rebuild with pack.py beside study 494. Run python -m unittest discover -s release, integration.py UX-Instinct-v2.18.30-candidate.zip and regress.py. All 255 tests passed. The disposable install passed 13 briefs and four exclusions. Skill validation passed. Of 123 archived briefs through study 495 only Switchboard changed, from 791 to 980 characters. The largest cue was 1,449 characters. This is a local candidate. It has not been installed globally.

[Halftone](../research-497/protocol.md) is the independent application test. The host supplies automatic hook output on assisted runs. This tests generation with the guidance available, without measuring whether an agent voluntarily opens a reference.

