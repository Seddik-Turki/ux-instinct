# UX Instinct · Diagnostic replay

Open Review.html for eight blind A/B pairs. Record design before opening the task, then vote on interaction. Export CSV before moving the file. The labels persist per browser and file. Results.html reveals both conditions and needs the pilot folder beside it. The offline HTML files work without installing the skill. Use synthetic data only.

After-Reopen.html is a separate ballot. It loads real browser storage captured after closing both tabs in the experiment. Look for Amber 236 and Basil 574 by using the app. Restart restores the original captured state. The gallery includes three runnable editor pairs in two typing orders. One candidate failed to start. It remains visible in Review.html, with no valid recovered state to show here. The input order was controlled. Some controls completed the first save before the second input. Check the overlap field in the snapshot records before interpreting a comparison.

The gallery uses isolated frames with simulated per-side storage and locks. It cannot reproduce cross-tab communication. Browser probes used offline top-level pages with separate contexts and the original unchanged HTML. Do not open raw generated files outside isolation. The general revisions are exactly the Round 38 revisions. Models made two independent candidate revisions each for both apps. These known drafts test a specific fix. They provide no estimate for unrelated apps or automatic discovery by the host.

## Local verification

Use Python with Pillow, Playwright and a local Edge browser. Run python review.py, python recovery_review.py, python report.py and python summary.py. Run verify.py, reopen.py, check_recovery.py and report_check.py with Python. The gallery checks recognize the known syntax error on its recorded trial. Other unexpected browser errors fail verification. Run python pack.py to repeat the checks in a clean extraction. No model requests are needed. The optional runner pilot.py can make hosted requests.

The frozen behavior probes and metadata are included. For the second Astra messenger, use beacon_alt.py and reconnect_alt.py with argument astra-r2-skill to target the equivalent send and reply controls. The initial ID-based selectors no longer matched that app. The two adapter scripts only change locators and the corresponding import. See findings.md after voting.
