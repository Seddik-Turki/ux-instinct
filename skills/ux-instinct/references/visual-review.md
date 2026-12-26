# Visual review evidence

### When controls share a narrow row

Keep the designed typography and use temporary overrides in a disposable browser page. At the narrowest supported width, enlarge the text, then try extra line, word and letter spacing separately from text enlargement. Compare the same states at normal settings after changes. Do not ship the overrides.

- Read the active title and primary action together. Give text and adjacent tools room to wrap. A grid parent can clip children even when the document fits. Check the rendered control, including the center and edges, before scrolling or using a tool that scrolls automatically.
- Tab to the last item of a horizontal room or project list. Can you read the selected label and see focus before activating it? A partly visible neighboring item is often intentional. Reveal the focused item within its own strip. Retain keyboard and pointer access and preserve the rest of the page.
- In chat, enter several lines and send once. In an editor, change the value by one step then reverse it. Compare the object, controls and captions together at the changed size. Respect the user's spacing. Avoid fixing overflow by shrinking type or hiding actions.

[The NHS test guide](https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/app/views/accessibility/partials/test-that-text-sizes-and-zooms-correctly.njk) discusses zoom, text spacing and inflexible containers. [GOV.UK design notes](https://designnotes.blog.gov.uk/2022/12/12/making-the-gov-uk-frontend-typography-scale-more-accessible/) explain the motivation for resizable typography. The focus and send checks are project experiments.


### When a visible control is hard to use

At the narrowest target width, inspect any icon that carries an action by itself. Can you tell what it does? Check both the rendered symbol and the accessible name. A menu can have a good name and an empty square on screen. For SVG sprites inspect the referenced shape, viewBox, stroke and fill on the rendered instance. Keep intentional filled artwork intact. Recheck hover, focus and any supported alternate color modes.

When a chat or activity feed has a floating jump action, pause at several scroll positions. Try a reaction or message action beneath it. If it blocks reading or clicking, first reuse available space near the composer or reserve a small strip while the jump action is present. Check for scroll jumps, loss of reading space and overlap as it hides. Do not add a jump action solely for this check.

If browser scripting is available, optionally evaluate [visual-probe.js](../scripts/visual-probe.js) as a function inside the affected frame. It returns candidate rectangles for missing or possibly unpainted local SVG references and controls with an obstructed center, substantial ancestor clipping or focus partly outside a scrollable area. Review the actual pixels and try the action before editing. A normal scroll boundary, an intentionally covered background in a dialog, and a confirmed obstruction have different remedies. This sample misses text-only overlaps, some partial coverage away from the center and most wholly offscreen elements, shadow trees and images drawn on canvas. Keep this probe out of production.

[USWDS icon guidance](https://github.com/uswds/uswds-site/blob/af13d80f071c3d897bee422f51954d9d7d156474/_components/icon/guidance/accessibility.md) distinguishes decorative and meaningful icons. [Mozilla Protocol](https://github.com/mozilla/protocol/blob/b453864f121ca58b2540952e857ea7343cfee7af/components/button/button--with-icon.readme.md) discusses color inheritance. The [W3C button example](https://github.com/w3c/wai-aria-practices/blob/7a4a3977f6a6939737a72e12a2845a82d97b446c/ARIA/apg/patterns/button/examples/button.md) shows sizing and paint for a reusable symbol. The jump-action check comes from local app tests.



### Short chat screens

Type four lines at 390 × 844. Reduce the height to 430 and rotate to 680 × 360. Can you read a message above the composer and the final draft line at the same time? Click Send once without scrolling. Then check a draft you scrolled back to edit. Keep the user's place. Scroll within the draft only when the user was following its end before reflow and the caret is still collapsed at the end. Respect selections, manual scrolling and IME composition. Repeat after sending if the field is replaced.

If focus remains but the field disappears, inspect its rectangle and each parent. Watch for a minimum height larger than the screen or a missing optional row that shifts the composer into a collapsed grid track. Reserve the composer row explicitly and let the thread shrink and scroll. On a short screen, trim excess padding or put existing tools alongside the field if it still has room to wrap. Check the date, pin, attachment preview and reactions together. Restore the usual desktop and portrait sizes and compare the opening design.

The optional probe flags a focused editor outside the viewport and a textarea scrolled away from its end with the caret at the end. Both require visual inspection. A user may have deliberately scrolled up. The probe does not determine which messages are readable, simulate a virtual keyboard or inspect a contenteditable caret. It must never move a user's selection or scroll position.

[NHS testing guidance](https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/app/views/accessibility/partials/test-that-text-sizes-and-zooms-correctly.njk) discusses limited landscape height and inflexible containers. [GOV.UK mobile guidance](https://accessibility.blog.gov.uk/2021/05/04/making-great-accessible-mobile-apps/) covers layout flexibility across orientations. The viewport sizes and message tests come from local experiments.



### Keep secondary information readable

Check the smallest useful text on the real surface first. Try an unselected project tab, a slider endpoint, a timestamp or a saved-state label. Read them at normal zoom on phone and desktop. Include active, hover and focus states when present.

Use the project's existing accessible color pairs. Aim for at least 4.5:1 for normal text and 3:1 for large text (24 CSS px regular or about 19 px bold). Test against the actual background, including the lightest or darkest region behind text over artwork. Account for transparency. Leave an intentional disabled state distinct.

When a secondary label is too faint, adjust its own tone within the palette. Preserve the title, spacing and relative emphasis. Avoid changing the shared muted color everywhere until you have checked its other surfaces. Compare the same screen again. Can you still find the current selection and primary action first? Check that icon colors inherited from the label still work.

### Keep related controls together

A section action can sit below its heading when space runs out. Check the whole page, including saved items below the opening view. Keep project tabs in a single strip with a clear link to the selected content. Check the last choice by keyboard and touch. Look just above and below each layout breakpoint. A wrapped header can fit perfectly and still push the artwork or the primary tool out of view.

[USWDS color guidance](https://github.com/uswds/uswds-site/blob/af13d80f071c3d897bee422f51954d9d7d156474/pages/design-tokens/color/overview.md) covers contrast and palette grades. [NHS cards](https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/app/views/design-system/components/card/index.njk) and [GOV.UK tabs](https://github.com/alphagov/govuk-design-system/blob/9fb22bb3fcad80ddd2f66b0554f633a5c1a91531/src/components/tabs/index.md) inform the layout checks.
