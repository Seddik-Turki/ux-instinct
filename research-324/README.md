# Fullscreen and independent tab interaction checks

[Try the eight Canopy previews](http://127.0.0.1:48731/320/Review) · [Check results](checks.csv)

Full screen A or B uses the existing frame. Click the blue planter, tap Right, exit fullscreen, and repeat. test_live.py checks the actual served controls at viewport widths 390 and 1280. It uses document.exitFullscreen to leave. All 32 moves affected only the planter, survived exit and retained the frame. Focus returned to the fullscreen button.

The adjacent arrow opens a fresh sandboxed preview in its own tab. standalone.py checks window.opener, an app-only page and repeated picking after resizing from 1280 to 390 to 1280. All 24 moves affected only the planter. The original comparison stayed unchanged for each of the eight apps. Keep the comparison open for standalone reloads.

Run both scripts with Edge, Playwright and Pillow, then audit.py. Tests use fresh browser contexts and do not submit votes. The widths simulate layout on Windows. Physical mobile browsers and OS-level shortcuts were outside this check. These are repeated measurements of existing apps.
