# UX Instinct 2.17.57 candidate

[Local archive](UX-Instinct-v2.17.57-candidate.zip) · [Continuity checks](release/ux-instinct/references/continuity.md)

Two optional checks cover [offline delivery](http://127.0.0.1:48731/249/Review) and [a selected word after a chat interruption](http://127.0.0.1:48731/251/Review). Each ends by closing both tabs and reading the saved result. Both tests worked well in the original assisted builds. They are useful regression cases. The [3D arrow comparison](http://127.0.0.1:48731/250/Review) found no additional misses specific to overlapping keys, so the existing keyboard guidance remains unchanged.

The build checks the 2.17.56 input hash and requires byte identity for all files except the two version labels and the continuity reference. Automatic activation and injected prompt length are unchanged. An agent opening the optional reference reads two additional paragraphs. This local archive remains uninstalled and has no new generated app scores.

Run python build.py and python -m unittest discover -s release. All 163 tests passed. SHA-256 893de1e5919174d58a54fe47470f41e197cb6c4dc015ca5707329cfaea7c6fc3.

