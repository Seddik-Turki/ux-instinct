# UX Instinct 2.7 · Analytical workflows

[Installable ZIP](UX-Instinct-v2.7.zip) · [Setup](release/INSTALL.md) · [Interactive comparison](Compare.html) · [Evidence and test cases](release/ux-instinct/references/analytics.md)

The skill adds six narrowly scoped checks to 2.6. The design skill still owns the initial screen. The interaction pass selects up to four checks, keeping the combined output within 1,450 characters. The ZIP includes the portable skill, optional project hook, local pairing tool, references, source links and tests. The demo, research scripts and archive stay outside the agent context.

## Try it

Open Compare.html in a browser. Choose Complete and sort by kWh. Select Birch. Toggle between versions. The baseline links by position and highlights Aster. The revision follows Birch's identity. With Mixed, only two measurements are real. Version B gives 6 kWh from zero and twelve. It excludes a missing reading and an estimate. With Offline there is no measured mean. This is a synthetic demonstration built to isolate these failures. It is not an agent output or a preference study.

## What changed

| Topic | Trigger | Failure to catch |
| --- | --- | --- |
| cellcontext | A wide or grouped data table | A value loses its row, group or unit after the layout changes |
| linkscope | Drill-down or linked views | Sorting changes which record a chart selects |
| observations | Sensor or time series | A missing value becomes zero, or an estimate becomes an observation |
| forecast | Forecast chart or uncertainty interval | An estimate contributes to actual totals |
| panelcompare | Trends compared across periods or panels | One missing day shifts an entire comparison |
| insight | Generated analytics summary | A delayed explanation describes the previous filter |

The existing chart, table and grid checks also cover keyboard access, stale summaries, sorting and virtual rows. A generic dashboard no longer assumes unsaved edits or list navigation. Bulk actions take priority over general table advice.

## How the sources were selected

The local title and abstract screen scanned 82,924 records across eight indexes, including 63,149 rows screened for other topics in the previous pass. The other six indexes contributed 19,775 additional rows. After requiring 150 abstract characters and deduplicating normalized titles, 67,876 titles remained. A focused title search produced 389 candidates. Scoring favors empirical evaluation and task outcomes. It ranks candidates for inspection and cannot establish study quality or relevance.

I reviewed 13 research abstracts and selected passages from four manuals for the guidance. The [evidence guide](release/ux-instinct/references/analytics.md) links each to its source and distinguishes design hypotheses from findings. [Local provenance](locators.json) records the source family, gzip batch, zero-based row and digest. No full paper review is implied.

## Verification

- 22 tests passed after extraction and the Codex skill validator accepted the portable skill.
- [Development cases](comparison.json) checked the intended topic and specific advice for 16 positive prompts. Version 2.6 met 3 and 2.7 met 16. For 12 exclusion prompts, 2.6 avoided the named unwanted topic in 10 and 2.7 in 12. The new checks were designed for these examples. This is a regression suite, not a blind comparison. All 73 earlier canonical prompts still select their expected topic.
- Edge at 390 × 844 and 1280 × 850 produced byte-identical resting card screenshots between A and B at each width. Keyboard selection, touch selection, sorting, missing readings, measurement-only totals, empty results, scoped clearing and horizontal overflow checks passed. The browser test exercises a hand-built example. It does not verify screen-reader output, model activation or user preference.

## Reproduce from the workspace

Run `python research-27/screen.py` for the local research shortlist. The release is already assembled. To regenerate catalogs from the frozen 2.6 baseline, run `python research-27/upgrade.py`. Run `python research-27/compare_routes.py` for the development comparison. Run `python research-27/build.py` to check the 17 source records and create a ZIP after clean extraction and testing. The screen and source verification require the local archive. The standalone tests in the ZIP need only Python 3.10 or newer. For the demo, run `python research-27/browser_test.py` with Playwright and Edge available.
