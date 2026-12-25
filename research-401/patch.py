from pathlib import Path
s=Path('../research-400/fix/route.py').read_text(encoding='utf8')
anchor=" if inline and 'both drafts selectable' in cue:"
assert s.count(anchor)==1
s=s.replace(anchor,""" # A send consumes the matching revision even when that tab still has focus.
 if inline and 'Separate Undo for EVERY prose field' in cue and 'Preserve newer drafts across tabs.' in cue:
  update=cue.replace('Preserve newer drafts across tabs.', 'Send once per shared draft revision ID. Recheck at commit. On remote Send retire matching text and Undo even if focused. Keep newer edits. Retyping identical text gets a new ID.')
  if len(update)<=LIMIT:cue=update
"""+anchor)
Path('candidate/route.py').write_text(s,encoding='utf8')
