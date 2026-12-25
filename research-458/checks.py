 if 'chat' in ids:
  for check in (
   'If drafts sync, send from another tab during IME replacement. Commit and cancel separately. Keep focus and the next keystroke. Undo twice then Redo and reopen. Only the new draft should return, even for identical text.',
   'Shared drafts: send elsewhere during IME. Keep focus. Undo/Redo must exclude sent revisions.'):
   if len(body)+1+len(check)<=LIMIT:
    body+=chr(10)+check
    break
