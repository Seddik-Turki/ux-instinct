# Selvedge · short-screen follow-up

[Six before and after examples](examples.html) · [Original blind ballot](http://127.0.0.1:48731/530/Review)

In the frozen trial only two of eight chats showed the end of a four-line draft, Send and a readable thread message together after rotation. This follow-up deliberately selects the six failures. These are individual local remedies. The original gallery, skill, generated files and votes remain unchanged.

All six adjusted views showed a complete message, the final draft line and Send at 680 × 360 after entering four lines at 390 × 844 and reducing the height to 430 first. All six retained the exact draft and focus, had no horizontal page overflow and cleared the draft with one copy of the test sentence on the page after one center click. Some sidebars and reactions still require scrolling. Dense headers and narrower draft fields deserve user review.

Eleven of twelve opening screenshot pairs were byte-identical at desktop and phone sizes. One desktop capture differed despite the height query being inactive. diff.py repeated captures with the style absent, applied and removed. It found no RGB difference in the six-image sequence. The original discrepancy remains unexplained.

### What to teach

- Check the actual rectangle of the composer and its ancestors. Two oversized minimum heights pushed it below the viewport. In a third app an optional row disappeared and the composer ended up with one pixel of grid space. Reserve explicit grid tracks or flex space for the composer. Let the thread shrink and scroll.
- Check the last typed line and a readable message at the same time. Reduce surplus vertical padding first. Place tools beside the field only if wrapping leaves enough width. The first experiment clipped the final line in one narrower composer. If the user was following the end before rotation, keep the caret in view. Respect an earlier selection or manual scrolling.
- Compare default desktop and phone screens after fixing landscape. Avoid hard-coding these case-specific dimensions into a universal rule.

### Evidence and limits

The local search covered 20,966 records and 12,053 distinct texts after filters. It returned 13 keyword matches. Four passages were checked against source hashes. [NHS testing guidance](https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/app/views/accessibility/partials/test-that-text-sizes-and-zooms-correctly.njk) discusses height-sensitive layouts in landscape. [GOV.UK mobile guidance](https://accessibility.blog.gov.uk/2021/05/04/making-great-accessible-mobile-apps/) emphasizes orientation flexibility. The chat-specific remedies come from local observations.

probe.py records geometry. trial.py contains baseline style experiments. verify.py, refine.py and last.py run progressively narrower follow-ups. gallery.py selects the final six screenshots and checks their rendering at two browser widths. This test simulates viewport changes in Edge. It does not emulate a real virtual keyboard, new attachments, long translations, every zoom level or the full interaction suite. A local CSS fix gives no evidence that agents will independently implement it.
