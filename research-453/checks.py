 hints=[]
 if scene and 'media' in ids:
  hints.append(('If labels float over the scene, measure their full boxes against titles, controls and each other after orbit, zoom and resize. Keep leaders anchored.', 'Check projected label overlap.'))
 if 'manipulation' in ids:
  hints.append(('Resize mid-drag. Hold still, move 1 px, reverse, cancel and release. Compare with fixed width. Rebase the grip or cancel cleanly.', 'Resize mid-drag. Move 1 px. No jump.'))
 if 'chat' in ids:
  hints.append(('Close immediately after typing and reopen. Send the recovered draft. Clear that text even at the same revision. Keep later typing.', 'Clear sent draft at same revision. Keep later edits.'))
 if 'editor' in ids or 'edits' in ids:
  hints.append(('Close immediately after the last edit, reopen twice and compare with a delayed close. Only test drafts meant to persist.', 'Close now vs later. Reopen twice.'))
 if 'manipulation' in ids:hints.sort(key=lambda x:'Resize mid-drag' not in x[0])
 for variants in hints:
  for hint in variants:
   if len(body)+1+len(hint)<=LIMIT:
    body+=chr(10)+hint
    break
