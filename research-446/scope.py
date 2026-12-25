def script_scope(msg,cue):
 if 'Pick visible geometry.' not in cue or 'Check startup' not in cue:return cue
 if not re.search(r'\bhtml\b',msg,re.I) or not re.search(r'\b(?:standalone|self[ -]contained|single[ -]file|one file)\b',msg,re.I):return cue
 if re.search(r'\b(?:modules?|esm|react|vue|svelte|angularjs|iife|global (?:functions?|bindings?|scope|variables?)|inline (?:handlers?|onclick)|onclick)\b',msg,re.I):return cue
 new=cue.replace('Check startup','Use IIFE. Check startup',1)
 if len(new)<=LIMIT:return new
 for old,short in [
  ('Avoid edge-on starts for draggable parts.', 'Avoid edge-on starts.'),
  ('Reproject grip on resize.','Resize reprojects grip.'),
  ('Keep grab offset. Raycast turn plane.', 'Raycast turn plane, keep offset.')
 ]:
  new=new.replace(old,short)
  if len(new)<=LIMIT:return new
 return cue
