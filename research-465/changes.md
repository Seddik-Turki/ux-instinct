### Keep a drag stable when the page moves

A canvas can move without resizing. During an object drag, scroll its page or ancestor, pause and move the pointer by one pixel. Reverse a few pixels. Compare with a fresh drag without scrolling. Test release and reopen separately from Escape and a late release.

For a rigid translation, express the previous and current client positions in the same current local coordinates. Account for any movement of the canvas origin in the stored grab offset before applying a ray or angular delta. A resize or a camera change can require a new projection. Rebase once per change and keep the sibling joint still. If tracking cannot continue, cancel cleanly without losing Redo. Do not disable page scrolling globally. Confirm normal scrolling and browser zoom after release.
