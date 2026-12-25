# UX Instinct 2.17.63 candidate

[Archive](UX-Instinct-v2.17.63-candidate.zip) · [Routing probes](routing.json)

The museum prompt in 270 produced gallery, manipulation and media with 2.17.62. This triggered a request to load separate checks, including thumbnail and slideshow behavior. The new route treats a physical gallery as a room when the prompt describes moving scene objects and a spatial inventory. Explicit image galleries and mixed requests retain the previous handling. Movement of artwork is recognized in a physical gallery. The Strata inline message grows from 574 to 1,425 characters, including keyboard, text fit, picking and resize guidance.

Of 19 development prompts about physical galleries, 2 activated the keyboard clause previously and all 19 do now. The other 26 retained their exact prior guidance, including six adversarial examples added after testing the first patch. This includes mixed requests that still do not get the dedicated keyboard hint. This is a narrow routing result. No generated app score is claimed for this candidate.

Run build.py using the pinned archive in 269, probe.py, python -m unittest discover -s release, venue.py, challenge.py, cases.py 271 and integration.py UX-Instinct-v2.17.63-candidate.zip. 173 tests, 45 venue variations, 12 challenge prompts, 56 inventory variations and 17 installation checks passed. The release is local and uninstalled. SHA-256 910912addfc9c051eab2704acd20f82e9d958a367c1e1149696b8ccd6ee31ebf.
