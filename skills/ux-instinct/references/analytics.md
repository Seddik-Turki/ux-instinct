# Inspecting linked analytics

Start from the existing chart, table or summary. Use only the check that matches the requested interaction. The examples below are engineering translations of abstracts and product manuals. They do not prescribe a chart type.

## Answer a question without hovering

Ask “Which series changed most?” and then “What was its value last Tuesday?” With the existing keyboard path, try both an overview and an exact lookup. Keep series, unit and timestamp associated with the value. After filtering, verify the accessible description and the marks describe the same result. For touch, selecting a point must still allow scrolling away. Avoid duplicating an already usable table.

[Azimuth](https://doi.org/10.1145/3597638.3608405) studied dashboard navigation and description, including a follow-up with five blind or low-vision participants. [Chart Reader](https://doi.org/10.1145/3544548.3581186) involved ten screen-reader users in co-design. Both support testing independent exploration. Neither proves one navigation widget works for every chart.

## Keep a value attached to its context

Read a cell near the bottom right after sorting and scrolling. Can a person recover the entity, group, time and unit? In a static table, use a caption or existing title and associate headers with cells. For irregular headers, test actual associations. In an interactive grid, move by keyboard, begin editing, move the caret and exit editing. Return focus to the same record after row recycling. Avoid adding a grid role to a plain table.

[Accessible web tables](https://doi.org/10.1145/3491102.3517469) and [an observational study with 18 participants](https://doi.org/10.1145/3643834.3661609) motivate the structure and exploration tests. Compare [GOV.UK table semantics](https://github.com/alphagov/govuk-design-system/blob/9fb22bb3fcad80ddd2f66b0554f633a5c1a91531/src/components/table/index.md), [Spectrum grid navigation](https://github.com/adobe/react-spectrum/blob/c630bc12577b0164b0c44e4830bb23780624d0f5/specs/accessibility/Table.mdx), [Polaris data tables](https://github.com/shopify/polaris/blob/3f7954ae42fabf26d63cee68c23ceebfd7ef0972/polaris.shopify.com/content/components/tables/data-table.mdx) and [NHS responsive tables](https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/app/views/design-system/components/table/index.njk). Their conventions address different components. Stacking is a poor default if adjacent numeric comparison is essential.

## Filter by identity

Select the smallest bar after sorting the table in descending order. The matching row may now be last. Hover over a different bar, then leave. A committed selection should survive the preview. Clear just that selection while keeping the period. Check the empty result and recovery. When linked views are shared, another person's inspection should not silently change local filters.

[MyBrush](https://doi.org/10.1109/tvcg.2017.2743859) separates source, relationship and destination. [Collaborative brushing](https://doi.org/10.1109/tvcg.2013.197) found that directly reflecting another user's brushing could interfere with independent work. [HindSight](https://doi.org/10.1109/tvcg.2016.2599058) found that interaction history influenced exploration in controlled experiments. Distinguish visited state from selected state if history is present. Do not introduce tracking just to implement this test.

## Avoid plausible but wrong numbers

For a measured-only mean, try 0, missing, 12 and an estimated 6. Expect 6 from two measurements. Change the estimate to 30 and verify the mean stays 6. Then remove all measurements. A blank result should not turn into a measured zero. Surface exclusions in the existing context. If the product uses imputation, reproduce its actual rule and disclose it.

For forecasts, inspect the last observation and the first projection at a date boundary. Verify the definition and units of any interval from the source. Never invent a probability or turn an estimate into an observation. [Two missing-data experiments](https://doi.org/10.1109/tvcg.2018.2864914) investigated judgment under different imputation and rendering choices. [Uncertainty experiments](https://doi.org/10.1109/tvcg.2014.2346298) found that encoding influenced decisions. Neither selects a universal aggregation rule.

## Compare like with like

Remove the second day from only one series. Inspect day three. Align by time key, including timezone, rather than by array index. For partial periods, compare like-for-like elapsed days or make the mismatch explicit. Try the task on a small screen. Keep a stable reference when animation is present.

[Mobile trend comparisons](https://doi.org/10.1109/tvcg.2019.2934397) found faster responses with small multiples in one experiment but accuracy varied by task. [Frame-count research](https://doi.org/10.1109/tvcg.2024.3372620) found that increasing the number of panels reduced accuracy across tested tasks. Avoid blindly replacing an animation with a wall of charts.

## Keep generated summaries honest

Switch filters twice and resolve the old request last. Verify heading, narrative, accessible output and exported values all reflect the same scope. A rise from zero to eight is an increase of eight units. Do not fabricate a percentage or a cause. A [five-professional case study](https://doi.org/10.1145/3706599.3720155) identified differences in precision, consistency and speculation. [Dashboard work practices](https://doi.org/10.1109/mcg.2021.3136545) describe sharing and intermittent use, so revisit an existing saved view and check what context survives.
