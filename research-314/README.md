# Fullscreen and standalone comparison apps

The active implementation is in ../review-hub/submit.js, loaded whenever a gallery is served. Original frozen HTML files and vote digests remain unchanged. The shared script attaches controls to the current live frames, including after changing pairs. The browser fullscreen API presents the selected frame without the review toolbar. A separate arrow opens an isolated page using the initial preview source and the same sandbox permissions. Its local object URL stays available while the review tab remains open.

Run fullscreen_test.py from ../review-hub with one or more gallery numbers, using Edge and Playwright. The script checks both sides at desktop and narrow widths, fullscreen element identity and geometry, live state preservation, focus return, standalone source and sandbox, opener isolation, pair changes and horizontal overflow. It exits with the browser API. It does not simulate an OS-level Escape keystroke.

Initial checks passed on 89, 303, 305, 307 and 311. After extending standalone URL lifetime, checks including reload passed on 305, 307 and 311. Historical captures show the phone toolbar and two actual fullscreen viewports. The before snapshot and initial appended script are archived here. Refer to the live implementation for the latest version. QA never submits real votes.
