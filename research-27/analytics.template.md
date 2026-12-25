# Inspecting linked analytics

Start from the existing chart, table or summary. Use only the check that matches the requested interaction. The examples below are engineering translations of abstracts and product manuals. They do not prescribe a chart type.

## Answer a question without hovering

Ask “Which series changed most?” and then “What was its value last Tuesday?” With the existing keyboard path, try both an overview and an exact lookup. Keep series, unit and timestamp associated with the value. After filtering, verify the accessible description and the marks describe the same result. For touch, selecting a point must still allow scrolling away. Avoid duplicating an already usable table.

[Azimuth](@0@) studied dashboard navigation and description, including a follow-up with five blind or low-vision participants. [Chart Reader](@1@) involved ten screen-reader users in co-design. Both support testing independent exploration. Neither proves one navigation widget works for every chart.

## Keep a value attached to its context

Read a cell near the bottom right after sorting and scrolling. Can a person recover the entity, group, time and unit? In a static table, use a caption or existing title and associate headers with cells. For irregular headers, test actual associations. In an interactive grid, move by keyboard, begin editing, move the caret and exit editing. Return focus to the same record after row recycling. Avoid adding a grid role to a plain table.

[Accessible web tables](@2@) and [an observational study with 18 participants](@3@) motivate the structure and exploration tests. Compare [GOV.UK table semantics](@13@), [Spectrum grid navigation](@14@), [Polaris data tables](@15@) and [NHS responsive tables](@16@). Their conventions address different components. Stacking is a poor default if adjacent numeric comparison is essential.

## Filter by identity

Select the smallest bar after sorting the table in descending order. The matching row may now be last. Hover over a different bar, then leave. A committed selection should survive the preview. Clear just that selection while keeping the period. Check the empty result and recovery. When linked views are shared, another person's inspection should not silently change local filters.

[MyBrush](@4@) separates source, relationship and destination. [Collaborative brushing](@5@) found that directly reflecting another user's brushing could interfere with independent work. [HindSight](@6@) found that interaction history influenced exploration in controlled experiments. Distinguish visited state from selected state if history is present. Do not introduce tracking just to implement this test.

## Avoid plausible but wrong numbers

For a measured-only mean, try 0, missing, 12 and an estimated 6. Expect 6 from two measurements. Change the estimate to 30 and verify the mean stays 6. Then remove all measurements. A blank result should not turn into a measured zero. Surface exclusions in the existing context. If the product uses imputation, reproduce its actual rule and disclose it.

For forecasts, inspect the last observation and the first projection at a date boundary. Verify the definition and units of any interval from the source. Never invent a probability or turn an estimate into an observation. [Two missing-data experiments](@7@) investigated judgment under different imputation and rendering choices. [Uncertainty experiments](@8@) found that encoding influenced decisions. Neither selects a universal aggregation rule.

## Compare like with like

Remove the second day from only one series. Inspect day three. Align by time key, including timezone, rather than by array index. For partial periods, compare like-for-like elapsed days or make the mismatch explicit. Try the task on a small screen. Keep a stable reference when animation is present.

[Mobile trend comparisons](@9@) found faster responses with small multiples in one experiment but accuracy varied by task. [Frame-count research](@10@) found that increasing the number of panels reduced accuracy across tested tasks. Avoid blindly replacing an animation with a wall of charts.

## Keep generated summaries honest

Switch filters twice and resolve the old request last. Verify heading, narrative, accessible output and exported values all reflect the same scope. A rise from zero to eight is an increase of eight units. Do not fabricate a percentage or a cause. A [five-professional case study](@11@) identified differences in precision, consistency and speculation. [Dashboard work practices](@12@) describe sharing and intermittent use, so revisit an existing saved view and check what context survives.
