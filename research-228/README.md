# UX Instinct 2.17.51 candidate

[Package](UX-Instinct-v2.17.51-candidate.zip) · [Development cases](matrix-228.json) · [Earlier behavior](matrix-225.json)

The frozen sound studio prompt activated chat guidance alone in 2.17.50. Changing only “sound brief” to “design brief” activated both editors. This version recognizes working on a brief across disciplines by checking what the edit verb acts on. It avoids matching edits to links, deadlines and settings. Messaging-only cues remain shorter. The full studio cue uses 1,449 characters.

The development matrix rose from 25/66 to 66/66 on editing examples and 9/16 to 16/16 on exclusions. These examples guided the changes. They provide regression coverage and cannot estimate accuracy on unseen prompts. The candidate is uninstalled. Studies 226 and 227 remain frozen on 2.17.50.

151 unit tests passed, along with 334 archived cases, 45 venue checks, 28 offline checks and 13 integration scenarios with four exclusions. Translation prompts still score 53/54. Revising translation notes activates editor guidance even though that test expects translation-only detection to stay off.

Run build.py with the sibling 225 archive, then matrix.py, python -m unittest discover -s release, coverage.py, venue.py, connect.py 228, cases.py 228 and integration.py UX-Instinct-v2.17.51-candidate.zip.

SHA256 6DDF39E0CBB47DA52DB994929DF6C046DC7B6454326E5AC0905A155A1F920373

archive_check.py compared the exact cues for 64 prior study records covering 28 distinct synthetic prompts. The sound studio was the only changed prompt.
