# UX Instinct 2.17.72 candidate

[Package](UX-Instinct-v2.17.72-candidate.zip) · [Before](units-306.json) · [After](units-309.json)

Canopy activated the 3D planner guidance but missed keyboard movement and short windows. The earlier inventory matcher expected the field name directly before the preposition identifying the inventory. The updated matcher also accepts units and phrases such as “positions (ft) of all props in the inventory”. When “list” is the verb in an inventory request, the inventory check handles it so stock and camera fields do not activate exhibit movement.

The 40 development positives went from 0 to 40 matches. The 18 development exclusions went from six false triggers to zero. These are constructed wording variants and are not independent app results. Among 81 archived briefs only Canopy changed, from 1,039 to 1,446 characters. Study 307 still uses the earlier hook.

Run build.py, units.py, python -m unittest discover -s release, probe.py, publishing.py, cases.py 309, venue.py, challenge.py, history.py, archive_check.py and integration.py UX-Instinct-v2.17.72-candidate.zip. The 183 unit tests, legacy probes and 17 temporary integration checks passed. No global installation.

SHA-256 6eb471167e152ef0e56b5b414e972782b3239d1d1d53a8aedd86ddc85deee121.
