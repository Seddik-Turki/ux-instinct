 if (inline and cue and 'Separate orbit.' in cue and 'Pick visible geometry.' in cue
     and re.search(r'\borbit(?:s|ing)?\b',msg,re.I)
     and not re.search(r'\b(?:zoom\w*|wheel\w*|scroll\w*|fixed|locked|orthographic|embedded|iframe|kiosk|touch[- ]only|keyboard[- ]only|orbit[- ]only|only orbit|no camera|no orbit)\b',msg,re.I)):
  extra=cue.replace('Separate orbit.', 'Separate orbit. Bound wheel zoom on viewer focus.',1)
  for old,short in [
   ('Distinct projection/storage IDs.', 'Separate view/store IDs.'),
   ('Avoid direct frame reads.', 'No direct frame reads.'),
   ('Escape, Tab away, blur, cancel or lost capture restores pose and redo.', 'Escape/Tab/blur/cancel/lost capture restores pose and redo.'),
   ('Ignore late release.', 'Ignore late up.'),
   ('Send A, type B, undo to empty and again. Redo only B.', 'Send A, type B. Undo twice to empty. Redo only B.'),
   ('Focus picked part.', 'Focus pick.'),
   ('Separate orbit. Bound wheel zoom on viewer focus.', 'Separate orbit. Focused wheel zoom.')
  ]:
   if len(extra)<=LIMIT:break
   extra=extra.replace(old,short)
  if len(extra)<=LIMIT:cue=extra

