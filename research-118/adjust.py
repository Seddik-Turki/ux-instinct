from pathlib import Path
p=Path('fields.txt')
s=p.read_text()
s=s.replace(" topics=set(ids)", """ topics=set(ids)
 if 'feed' in topics and has(r'shared scratchpad',msg.lower()) and not has(r'feed|timeline|posts?',msg.lower()):topics.discard('feed')""")
s=s.replace('promotional) page','promotional) (?:page|site)|(?:chat|messaging) (?:is )?(?:disabled|excluded|unavailable)|(?:post(?:ing)? |send(?:ing)? )?links? to (?:the |a |an )?(?:document |text |report )?editor|(?:write|send) notes to (?:one another|each other)|dashboard (?:about|showing)')
s=s.replace(" if has(r'(?:no|omit",r""" text=re.sub(r'\b(?:no|without|omit) (?:a |the )?(?:message|chat) (?:queue|history|notifications?|search)\b',' ',text)
 if has(r'(?:no|omit""")
s=s.replace("noun=r'(?:documents?", "noun=r'(?:texts?|agendas?|documents?")
s=s.replace(" (?:[\\w-]+ )"," (?)") if False else s
s=s.replace(r'(?:[\w-]+ )',r'(?:(?!(?:and|messages?|in|to|or|send|about|with|for)\b)[\w-]+ )')
s=s.replace('users|people|authors|editors','you|we|users|people|authors|editors')
p.write_text(s)
p=Path('build.py')
s=p.read_text()
s=s.replace('for sub in [',r'''s=s.replace('  ids,_,scene,detail=plan(msg)',"""  ids,_,scene,detail=plan(msg)
  if not ids and re.search(r'\\bchatting with\\b',msg,re.I) and writing_with_chat(msg,['chat']):
   ids,_,scene,detail=plan(re.sub(r'\\bchatting with\\b','chat with',msg,flags=re.I))""")
for sub in [''')
p.write_text(s)

