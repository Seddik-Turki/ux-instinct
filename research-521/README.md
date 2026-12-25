# Chat drafts after rotation

Read after voting. Both ballots still contain the original apps. This local experiment used existing builds, with no new model generations.

## Observation

I read the final line in 24 saved browser screenshots at 680 × 360 following a four-line insertion at 390 × 844 and a reduction to 390 × 430. The final words were readable in 17, absent in six and partly cut off in one. Focus, draft data and a reachable Send button alone missed the problem. Some builds with a small scroll gap showed all the words. The 12 px threshold in trial.py selects the seven already confirmed cases for replay and should not be used as a general visibility test.

| Study | Plain | Earlier candidate | Revised candidate |
| --- | --- | --- | --- |
| Plinth | 0/4 clipped | 0/4 on 2.18.31 | 3/4 on 2.18.32 |
| Fieldwork | 0/4 clipped | 3/4 on 2.18.32 | 1/4 partial on 2.18.33 |

Each group has two Sol and two Astra builds. These counts do not establish causation or a design preference. The two studies have different briefs.

## Local experiment

The initial pin.js trial brought the last line into view on all seven, verified by reading the new landscape screenshots. Some earlier lines now scroll out of view. This does not resolve every problem with the surrounding message list or short landscape layouts.

The follow.js replay also listens for replacement fields after sending. It changes only internal textarea scroll position when the author was following the end. See repeat.py and verify.py for the second draft, geometry, selection and manual scroll checks. The manual scroll test sets scrollTop directly. This is desktop Edge at mobile sizes, with no real soft keyboard, touch gesture or IME session. Six opening images matched exactly. For the remaining build, check_opening.py recorded variation inside a graphic before injection and no difference at injection on a separate run. Geometry is measured independently.

## Skill candidate

Run build.py from here to package 2.18.34 from the frozen 2.18.33 archive. Only the chat cue and its supporting reference changed in the behavior guidance. It asks for four lines and rotation and conditions scrolling on prior position. The package contains guidance, not an injected browser script. The comparison in delta.json covered 128 saved briefs, with five changes of minus two characters and a maximum of 1,448 characters. Run python -m unittest discover -s release for the 263 tests. New generations would be needed to measure adoption.

## Source review

sources.py screened 4,545 archived records from five collections and returned 29 unique GitHub pages with both editing and layout terms. Manual checks included W3C grid and toolbar patterns, NHS text input and character count guidance and a Zulip terminal FAQ. They did not directly establish this chat behavior. The recommendation comes from the observed screenshots and replay. See archive.json for source URLs and digests, and ../research-520/notes.md for the separate book review.
