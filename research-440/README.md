# UX Instinct 2.18.15 · Send button candidate

[Candidate ZIP](UX-Instinct-v2.18.15-candidate.zip) · [Matched diagnostic](http://127.0.0.1:48731/439/Review) · [Observed browser behavior](../research-439/README.md)

The inline guidance for combined 3D editing, edition restore and chat now asks the agent to bind Send clicks directly. In Wings the shorter variant omitted this instruction. In one original app, clicking the restored draft's Send button failed while pressing Enter succeeded. The reference explains how to avoid relying on form submission from a sandboxed editor. Existing triggers and default detailed mode are unchanged.

Candidate archive SHA-256 2afa36271c3ce91c272aed5c2699b04ceb408835ec352933a35ec3e37d5c6a8e. No global installation. Rebuild with pack.py after placing the previous study alongside this directory. Run stress.py, regress.py, python -m unittest discover -s release, and integration.py with the ZIP path. The tests use a disposable project and restore its pre-existing dummy hook.

All 232 tests passed. The default install passed 13 prompts and four exclusions. A separate --inline installation returned the 1,445-character hint in wings.txt from the unmodified Wings prompt and stayed silent for the backend-only check. The eight combinations of offline messaging, attachments and threads retained the required checks within 1,439 to 1,450 characters. Guidance changed for seven of 116 historical briefs, each growing by one character.

The A/B prototype isolates an implementation fix in one example. Fresh model outputs have not yet tested this candidate. Study 437 compares the two earlier versions.
