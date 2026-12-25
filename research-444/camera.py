def initial_camera(msg,cue):
 if 'Pick visible geometry.' not in cue:return cue
 # Respect explicit camera directions. A fixed view may need a separate grip.
 if re.search(r'\b(?:fixed|locked|specified|prescribed|unchanged|preserve|keep|match|retain|exact|custom|front|side|top|top.down|orthographic|isometric|overhead|edge.on|first.person|bird.s.eye)\b[^.!?\n]{0,40}\b(?:view|framing|camera|perspective|angle)\b|\b(?:camera|view)\b[^.!?\n]{0,32}\b(?:fixed|locked|unchanged|azimuth|elevation|degrees|edge.on)\b',msg,re.I):return cue
 s=cue.replace('Pick visible geometry.','Avoid edge-on starts for draggable parts. Pick visible geometry.')
 if len(s)<=LIMIT:return s
 for a,b in [
  ('Avoid scene/label overlap on desktop, split and phone.', 'No label overlap desktop/split/phone.'),
  ('Distinguish projection/storage names.', 'Distinct projection/storage IDs.'),
  ('Keep grab offset. Raycast pivot plane.', 'Raycast pivot plane, keep offset.'),
  ('Shift-drag if free: 4px/degree. Rebase on toggle.', 'Free Shift-drag 4px/degree. Rebase toggle.'),
  ('Keep typing history per edition.', 'Undo per edition.'),
  ('Clone both texts. Archive edits first.', 'Clone both. Archive edits.'),
  ('Clear on durable enqueue. Retry by ID online.', 'Clear on durable enqueue. Retry by ID.'),
  ('Keep reply IDs and scroll.', 'Keep reply IDs/scroll.'),
  ('Test immediate Ctrl+Shift+Z twice to replay restore then typing.', 'Test immediate Ctrl+Shift+Z twice: replay restore then typing.'),
  ('Sync tabs by project, field and part key.', 'Sync tabs by project/field/part key.'),
 ]:
  s=s.replace(a,b)
  if len(s)<=LIMIT:return s
 return cue

