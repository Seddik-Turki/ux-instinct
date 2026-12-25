# When an erased message returns

[Eight interactive pairs](http://127.0.0.1:48731/258/Review) · [Protocol](protocol.md) · [Results](results.csv)

These 32 fresh browser contexts use 16 archived Floret and Nightjar apps. They measure how an existing chat draft interacts with document editing in a second tab of the same project. Each app ran once with deletion and once with replacement. All 32 preserved the edited notes, with neither marker in the transcript.

| Observation | Without | With |
|---|---:|---:|
| Both tabs initially saw the draft | 4/8 | 8/8 |
| Erased message returned among those with a shared draft | 4/4 | 0/8 |
| Correct replacement and notes after closing both tabs | 0/8 | 8/8 |

The four controls without an initial shared draft reopened empty even after deliberate replacement. They do not establish reliable deletion. The other four reopened with the old draft in both conditions. These results concern the active composer, not removal from every underlying storage location.

Run run.py 234 show and run.py 244 show followed by inspect_runs.py, gallery.py and compare.py. The gallery uses the adapted previews from study 249. check_sequence.py verified 320 table rows and keyboard replay. live.py for each study verified typing in 32 previews across two widths. ballot_test.py verified Submit on a separate server.
