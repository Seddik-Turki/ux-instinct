def consumed(msg,cue):
 if not all(x in cue for x in ('Prefix SVG IDs.', 'Retire sent history across tabs.', 'Bind Send click', 'Use IIFE.')):return cue
 new=cue.replace('Prefix SVG IDs.', 'Prefix SVG IDs. Test tab content.').replace('Keep later edits.', 'Clear sent draft on same rev. Keep later edits.')
 for old,short in [
  ('Avoid edge-on starts for draggable parts.', 'Avoid edge-on starts.'),
  ('Sync tabs by project, field and part key.', 'Sync tabs per project/field/part.'),
  ('Reproject grip on resize.', 'Resize reprojects grip.'),
  ('Test immediate Ctrl+Shift+Z twice to replay restore then typing.', 'Try immediate Ctrl+Shift+Z x2: replay restore then typing.'),
  ('No label overlap desktop/split/phone.', 'No overlap desktop/split/phone.'),
  ('Ignore typing and IME.', 'Skip typing/IME.'),
  ('Test immediate Ctrl+Shift+Z twice: replay restore then typing.', 'Try immediate Ctrl+Shift+Z x2: replay restore then typing.'),
  ('Distinct projection/storage IDs.', 'Separate view/store IDs.'),
  ('Avoid direct frame reads.', 'No direct frame reads.'),
  ('Focus picked part.', 'Focus pick.'),
  ('Escape, Tab away, blur, cancel or lost capture restores pose and redo.', 'Escape/Tab/blur/cancel/lost capture restores pose and redo.'),
  ('Ignore late release.', 'Ignore late up.'),
  ('Send A, type B, undo to empty and again. Redo only B.', 'Send A, type B. Undo twice to empty. Redo only B.')
 ]:
  if len(new)<=LIMIT:return new
  new=new.replace(old,short)
 return new if len(new)<=LIMIT else cue


