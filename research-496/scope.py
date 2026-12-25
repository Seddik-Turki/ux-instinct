    if 'Keep drafts per room' in cue and not re.search(r"\b(?:read[- ]only|view[- ]only|no sending|without sending|no (?:message )?composer|no undo|disable undo|without undo|(?:keep|preserve|retain) (?:the )?(?:sent |native |existing )?(?:undo|history)|undo send|recall sent|no remount|never remount)\b",msg,re.I):
     history=' When clearing a confirmed send in either tab, replace and rebind the textarea to reset native history. Preserve focus and newer edits. Send A, type B, undo twice then redo. Never revive A.'
     if len(cue+history)<=LIMIT:cue+=history
