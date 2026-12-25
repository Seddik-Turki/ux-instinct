## Fine control of rotating parts

For an editable hinge, dial or screen, test whether a user can land on an adjacent degree with a short drag. A grip near a pivot can move by dozens of degrees in a few pixels. Keep normal dragging attached to the grabbed point. When fine control matters and Shift is free, let Shift-drag make small horizontal adjustments. Start around four CSS pixels per degree for whole-degree controls. Keep existing constraints and conventions. Leave camera orbit and selection shortcuts alone. Preserve an accessible numeric or arrow-key alternative for people without a modifier key.

Capture the initial pose once. Track an unrounded angle. Whenever Shift changes or the viewport resizes, anchor the next movement at the last pointer coordinates and current raw angle. When leaving precision mode, recompute the ray intersection before using another angle delta. A stationary pointer must keep the same pose. Clamp the displayed angle while retaining overshoot. One release makes at most one history entry.

Try a five-degree target, a larger turn and then a one-degree correction from two camera views. Reverse the path. Press and release Shift mid-drag, resize, switch browser tabs and release late. Verify cancellation preserves the old pose and redo stack. Check normal dragging, text selection and IME again.

In sandboxed previews, send editor values, selection and commands through a source-checked message channel. Test initial text, Send and Undo inside the actual preview. Direct access to a nested editor document can work outside the sandbox and fail inside it.
