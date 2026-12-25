# First-party archive review

The local archive supplied 2,001 records from seven documentation hosts. The integrity and length checks in scan.py left 1,202 candidates, 774 short records and 25 duplicates. See coverage.csv and inventory.json for hashes, dates and URLs. No Material 3 record cleared the length filter. This describes the saved extraction only. Nine selected pages informed the checks below. They are guidance, with no estimate of complaint frequency or visual preference.

| Archived guidance | Application to a small interactive view |
|---|---|
| [GOV.UK layout](https://design-system.service.gov.uk/styles/layout/) and [Scottish Government spacing](https://designsystem.gov.scot/styles/responsive-spacing) | Start with a single column on small screens. Adjust selected spaces at breakpoints while preserving consistent grouping. |
| [Adobe component spacing](https://spectrum.adobe.com/foundations/layout-and-structure/spacing/component-spacing) and [button groups](https://spectrum.adobe.com/web/swc/components/button-group) | Check spacing against type size. Make the primary action easy to distinguish from secondary actions. |
| [Fluent toolbar](https://fluent2.microsoft.design/components/web/react/core/toolbar/usage/) and [Carbon text toolbar](https://www.carbondesignsystem.com/building-blocks/core/patterns/text-toolbar) | Keep related controls together. When an existing toolbar runs out of room, place lower priority tools in overflow before adding a second row. |
| [Carbon overflow](https://www.carbondesignsystem.com/building-blocks/core/patterns/overflow-content) | Check that labels, headings and errors remain meaningful and readable at reduced dimensions. |
| [W3C whitespace](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o3p10-whitespace/) and [foreground clarity](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o3p11-unobscured-foreground/) | Keep visual separation between groups and text clear of busy backgrounds. These are supplemental patterns. |

## Local test derived from this guidance

Keep the normal composition as a visual reference. Type multiple lines, shorten the viewport, then restore it. Look for overlapping copy, obscured actions and lost context. Try the action without scrolling the page. If it fails, first test a height-only change to secondary spacing and the draft scroll area. Compare the original and revised normal views again. The dimensions, four-line sample and CSS in study 511 are local experimental choices.
