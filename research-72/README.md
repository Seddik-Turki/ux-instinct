# Margin · Study 72

Open Review.html in Edge or Chrome. Vote before revealing the labels. Save a version, type a sentence, accept the change and use Reopen. Check the sentence and decision. Try undo and redo, then expand the saved version in History. Export your vote as CSV.

## What this comparison establishes

One side is the original guided editor from Study 71. The other applies a handwritten change to that same editor. The resting markup and styles are identical. The change saves the working text and review decision separately from explicitly saved versions. It retains one prior and one following undo state across reopening. It is a single-document reference implementation. Concurrent editing, long history across restarts and sensitive content are outside this example.

Native offline Edge checks covered Accept and Reject at widths of 390 and 1280 pixels. Both versions retained the explicit snapshot. Only the patch restored the later sentence and review decision and passed undo and redo after reopening. The embedded gallery repeated the Accept path on each side, checked an actual preview, saved ballots and exported CSV at both widths. Browser storage in the gallery is simulated. No user votes were collected.

## What the packaged selector establishes

The separate 2.16.2 preview chooses reviewedits, versions and editor for the exact originally skipped Margin request. The hook hint is 563 characters. It includes a reminder about working drafts alongside review undo if the checks command fails. The selector passed 99 earlier examples and 334 historical checks. The 99 include cases used for tuning. The clean package passed 72 unit tests. Temporary installation covered 13 activation examples and four exclusions.

This is a local intervention and a selector test. It does not measure how often a fresh model will implement the change. No new model generation or live hook installation occurred. Follow INSTALL.md in the included skill ZIP for a test installation.
