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

If browser scripting is available, optionally evaluate [visual-probe.js](../scripts/visual-probe.js) as a function inside the affected frame. It returns candidate rectangles for missing or possibly unpainted local SVG references and controls with an obstructed center, substantial ancestor clipping or focus partly outside a scrollable area. Review the actual pixels and try the action before editing. A normal scroll boundary, an intentionally covered background in a dialog, and a confirmed obstruction have different remedies. This sample misses text-only overlaps, some partial coverage away from the center and wholly offscreen elements, shadow trees and images drawn on canvas. Keep this probe out of production.

[USWDS icon guidance](https://github.com/uswds/uswds-site/blob/af13d80f071c3d897bee422f51954d9d7d156474/_components/icon/guidance/accessibility.md) distinguishes decorative and meaningful icons. [Mozilla Protocol](https://github.com/mozilla/protocol/blob/b453864f121ca58b2540952e857ea7343cfee7af/components/button/button--with-icon.readme.md) discusses color inheritance. The [W3C button example](https://github.com/w3c/wai-aria-practices/blob/7a4a3977f6a6939737a72e12a2845a82d97b446c/ARIA/apg/patterns/button/examples/button.md) shows sizing and paint for a reusable symbol. The jump-action check comes from local app tests.



### Chat on a short screen
Use the existing composer and shortcut controls. Type four lines, reduce height, then rotate. Read the last line in the screenshot. A focused field can hide the actual words. Keep Send reachable and leave room to read the thread.
If the user was following the end, keep the last line in view by scrolling inside the draft after reflow. Check focus and a collapsed caret at the end before adjusting. Respect manual scrolling, earlier edits, selections and composition. Repeat after sending if the field is replaced. Compare the opening design before and after the fix.


## Check what stays visible during use

- For an adjustable 3D part, Tab to its control on a short landscape screen and press an arrow. Can you see the part move, the value change and the focus ring together? At 680 x 360 reserve room for the slider before sizing the scene. Check the canvas and its container together. Keep the artwork clear of captions and toolbars. On keyboard focus reveal both the model and the slider. Preserve the chosen camera and zoom. Drag without moving the page. Preserve the design at full size. If focus scrolls the part away, try a compact arrangement at that height before adding controls.
- For chat, enter a multiline draft and shorten the viewport. Check that the latest line, nearby conversation and Send stay visible together. Let long drafts scroll within the field. Restore the original size and compare the layout again.

These are project tests derived from local app reviews. [W3C slider keys](https://www.w3.org/WAI/ARIA/apg/patterns/slider/) describe incremental adjustment. The [W3C multi-thumb example](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/examples/slider-multithumb/) keeps feedback close to focus. [Scottish Government responsive spacing](https://designsystem.gov.scot/styles/responsive-spacing) illustrates selective adjustments to spacing.


Local archive sample. Each link identifies the repository revision stored in the archive. The questions below are project interpretations. Product behavior is an example, not a requirement for every app.

## Reading order

Look at the shape of the whole page before reading individual labels. Check the type hierarchy and line breaks at the same viewport. [uswds/uswds-site](https://github.com/uswds/uswds-site/blob/af13d80f071c3d897bee422f51954d9d7d156474/_components/typography/typography.md)

## Action emphasis

After adding shortcuts or recovery, can you still pick out the primary action? Avoid turning each interaction rule into a visible button. [uswds/uswds-site](https://github.com/uswds/uswds-site/blob/af13d80f071c3d897bee422f51954d9d7d156474/_components/button/guidance/usability.md)

## Composers

Check how the message area grows after several lines of text. Essential labels must still make sense after typing. [uswds/uswds-site](https://github.com/uswds/uswds-site/blob/af13d80f071c3d897bee422f51954d9d7d156474/_components/text-input/guidance/usability.md)

## Interruptions

Avoid surprising the user with an unsolicited dialog. Check that a triggered dialog fits its content. [uswds/uswds-site](https://github.com/uswds/uswds-site/blob/af13d80f071c3d897bee422f51954d9d7d156474/_components/modal/guidance/usability.md)

## Data density

Check whether long prose is trapped in narrow cells and whether the columns really support comparison. [uswds/uswds-site](https://github.com/uswds/uswds-site/blob/af13d80f071c3d897bee422f51954d9d7d156474/_components/table/guidance/when-to-consider-something-else.md)

## Spacing

Reuse the project spacing scale. Check gaps around new feedback at small and large text sizes. [uswds/uswds-site](https://github.com/uswds/uswds-site/blob/af13d80f071c3d897bee422f51954d9d7d156474/pages/design-tokens/spacing-units.md)

## Toolbars

Where related controls already form a toolbar, keep its keyboard navigation and visual grouping aligned. [w3c/wai-aria-practices](https://github.com/w3c/wai-aria-practices/blob/7a4a3977f6a6939737a72e12a2845a82d97b446c/ARIA/apg/patterns/toolbar/toolbar-pattern.md)

## Orientation

Keep the identity of the current service visible alongside navigation. This source is a component example. [UKHomeOffice/design-system](https://github.com/UKHomeOffice/design-system/blob/6c11eaad0504d0431306bfe176036bb14a41de43/components/service-navigation/README.md)

## Alternate access

When a ribbon collapses, verify an existing route to its actions. A tooltip alone cannot expose the command on touch. [obsidianmd/obsidian-help](https://github.com/obsidianmd/obsidian-help/blob/50c20c5bae8441eb229711dd85c52f9c15f4e4b1/en/User%20interface/Ribbon.md)

## Small screens

Check that reopening the side panel remains discoverable on touch. [obsidianmd/obsidian-help](https://github.com/obsidianmd/obsidian-help/blob/50c20c5bae8441eb229711dd85c52f9c15f4e4b1/en/User%20interface/Sidebar.md)

## Full screen

Test edge controls against phone cutouts and system gesture areas. [playcanvas/developer-site](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/user-manual/user-interface/safe-area.md)

## Responsive controls

Check how related controls wrap as width changes. Preserve order and reachability. [playcanvas/developer-site](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/user-manual/user-interface/layout-groups.md)

## Commerce

Compare the header, core content and secondary regions before adding an action. Preserve the intended column structure. [AdobeDocs/commerce-admin.en](https://github.com/AdobeDocs/commerce-admin.en/blob/815ccfa06410a4fe611bb6f0d1681e95797f6289/help/content-design/page-layout.md)

## Appearance modes

If a theme toggle exists, inspect the same content in each mode before signing off on legibility. [RocketChat/docs](https://github.com/RocketChat/docs/blob/22db3da53e494fd5b89e0278047256f8de6f6f3c/use-rocket.chat/user-guides/user-panel/accessibility-and-appearance.md)

### Keep secondary information readable

Check the smallest useful text on the real surface first. Try an unselected project tab, a slider endpoint, a timestamp or a saved-state label. Read them at normal zoom on phone and desktop. Include active, hover and focus states when present.

Use the project's existing accessible color pairs. Aim for at least 4.5:1 for normal text and 3:1 for large text (24 CSS px regular or about 19 px bold). Test against the actual background, including the lightest or darkest region behind text over artwork. Account for transparency. Leave an intentional disabled state distinct.

When a secondary label is too faint, adjust its own tone within the palette. Preserve the title, spacing and relative emphasis. Avoid changing the shared muted color everywhere until you have checked its other surfaces. Compare the same screen again. Can you still find the current selection and primary action first? Check that icon colors inherited from the label still work.

### Keep related controls together

A section action can sit below its heading when space runs out. Check the whole page, including saved items below the opening view. Keep project tabs in a single strip with a clear link to the selected content. Check the last choice by keyboard and touch. Look just above and below each layout breakpoint. A wrapped header can fit perfectly and still push the artwork or the primary tool out of view.

[USWDS color guidance](https://github.com/uswds/uswds-site/blob/af13d80f071c3d897bee422f51954d9d7d156474/pages/design-tokens/color/overview.md) covers contrast and palette grades. [NHS cards](https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/app/views/design-system/components/card/index.njk) and [GOV.UK tabs](https://github.com/alphagov/govuk-design-system/blob/9fb22bb3fcad80ddd2f66b0554f633a5c1a91531/src/components/tabs/index.md) inform the layout checks.
