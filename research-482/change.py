 if inline and cue and not re.search(r'\b(?:send (?:the )?(?:latest|newest|current) (?:draft|version|text) on (?:release|click)|send on (?:pointerdown|press)|no send button|keyboard[- ]only)\b',msg,re.I):
  if 'Send once per revision.' in cue and 'Retire sent history across tabs.' in cue:
   revised=cue.replace('Send once per revision.', 'Send once per rev unchanged since press.')
   for old,short in [
    ('Ctrl/Cmd+Z, Shift redo in scene or slider.', 'Scene/slider Ctrl/Cmd+Z, Shift redo.'),
    ('Native Undo per field/project.', 'Native Undo/field/project.'),
    ('Ignore late up.', 'Skip late up.'),
    ('Separate view/store IDs.', 'Unique view/store IDs.'),
    ('Styled titled srcdoc.', 'Style titled srcdoc.'),
    ('Sync tabs per project/field/part.', 'Sync tabs by project/field/part.'),
    ('Save edits only. Skip preedit.', 'Save edits only, no preedit.')
   ]:
    if len(revised)<=LIMIT:break
    if len(short)<len(old):revised=revised.replace(old,short)
   if len(revised)<=LIMIT:cue=revised
  elif ('Keep drafts per room' in cue or 'Only clear the sent revision' in cue) and re.search(r'\b(?:shared drafts?|sync(?:ed|s|ing)? drafts?|cross[- ]tab|multiple tabs|another tab|two tabs)\b',msg,re.I):
   extra=' Cancel Send if the room or draft revision changed between press and click. Keep the newer draft.'
   if len(cue+extra)<=LIMIT:cue+=extra