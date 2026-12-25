 if inline and cue and 'Pick visible geometry.' in cue and 'wheel zoom' in cue:
  revised=cue.replace('Bound wheel zoom on viewer focus.', 'Bound unmodified wheel zoom on focus.').replace('Focused wheel zoom.', 'Focused unmodified wheel zoom.')
  revised=revised.replace('Resize: reproject the grip with offset.', 'Scroll/resize: reproject grip & offset.')
  for old,short in [
   ('Use distinct names for storage and projection.', 'Distinct storage and projection names.'),
   ('Rebase on scroll/resize.', 'Rebase scroll/resize.'),
   ('Clamp pose, keep raw total.', 'Clamp pose, keep raw sum.'),
   ('Preserve remote edits or stop.', 'Keep remote edits or stop.'),
   ('Unwrap signed angles.', 'Unwrap angles.')
  ]:
   if len(revised)<=LIMIT:break
   revised=revised.replace(old,short)
  if len(revised)<=LIMIT:cue=revised
