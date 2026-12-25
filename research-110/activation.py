def mixed_history(msg,ids):
 # Inline support for prose editing alongside room-scoped messaging.
 topics=set(ids)
 if not topics&{'outbox','chat'} or topics-{'editor','edits','versions','outbox','chat','reentry'}:return False
 text=' '.join(msg.lower().split())
 if has(r'(?:screenshot|mockup|illustration|picture|tour|features?) of (?:a |an |the )?(?:\w+ ){0,2}editor|(?:marketing|promotional|landing) page for|tutorial (?:on|about|explaining)|read.only|preview.only|view.only|cannot edit',text):return False
 if has(r'(?:without|disable|omit|exclude|no|do not (?:include|add|provide)) (?:an? |the )?(?:editor|chat|editing|messages?|autosave|(?:saved |earlier |previous )?versions?|(?:version|revision|edit) history)',text):return False
 version=r'(?:(?:earlier|prior|past|saved|older|previous|old) (?:versions?|revisions?|drafts?)|(?:version|revision|edit|dated) history)'
 noun=r'(?:'+PROSE+r'|texts?|documents?|scripts?|notes?|summaries|summary|running orders?|rundowns?|descriptions?|recipes?|memos?|reports?|copy)'
 action=r'(?:writ(?:e|ing)|revis(?:e|ing)|draft(?:ing)?|edit(?:able|ing)?|take|taking|compose|composing|author(?:ing)?)'
 target=rf'(?:{noun} editor|{action} (?:[\w-]+ ){{0,3}}{noun}|{noun} (?:the |a |an )?(?:\w+ )?can (?:edit|revise))'
 if not has(target,text):return False
 if has(r'(?:do not|never|cannot|can.t) (?:let |allow )?(?:users? |people |them )?(?:to )?restor\w*|(?:preview|view|read|reference) only|for reference only',text):return False
 for v in re.finditer(r'\b'+version+r'\b',text):
  tail=text[v.end():]
  if re.match(r' (?:of |for (?!each |every ))',tail) and not re.match(rf' (?:of|for) (?:(?:the|a|an|each|our|their|my|this) )?(?:[\w-]+ ){{0,2}}{noun}\b',tail):continue
  if has(target,text[max(0,v.start()-115):v.start()]) or has(target,text[v.end():v.end()+80]):return True
 return False


