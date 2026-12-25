from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-242').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='648ce782ad327727b1f84481829916f8d32dfc5dc4674b3c1dae8c56da749ab7'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.54 candidate',b'2.17.55 candidate')
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[n].decode()
 mark=' # Scope editing to a product user. Keep direct copywriting exclusions intact.'
 assert s.count(mark)==1
 s=s.replace(mark,mark+r"""
 if has(r'chat|messaging',text) and not has(r'shell|powershell|python|cli|bash|command.line|automatically|generate|copywriting',text):
  text=re.sub(r'\b((?:build|create|make|design|implement) (?:an? |the )?(?:(?:web|interactive|online|collaborative) )?(?:tool|app|workspace|website) (?:to|where (?:users|writers|authors) can) )(?:write|draft|edit|revise) (?:an? |the )?(script|essay)(?= and (?:chat|message)\b)',r'\1use a \2 editor',text)
""")
 a=s.index('def writing_with_chat(')
 b=s.index('def manual_sequence(',a)
 t=s[a:b]
 mark=' topics=set(ids)'
 t=t.replace(mark,mark+r"""
 if 'feed' in topics and re.search(r'\bchat room\b',msg,re.I):
  # Recheck only the ambiguous phrase. Preserve independently requested feeds.
  clean=re.sub(r'\bchat room\b','chat',msg,flags=re.I)
  if not has(r'feed|timeline|posts?|news|stream|activity log',clean.lower()) and 'feed' not in plan(clean)[0]:topics.discard('feed')""")
 t=t.replace(' if prose_list(text):return True',r""" if has(r'(?:chat rooms?|team chat|chat) (?:is |are )?(?:disabled|off|excluded|unavailable)|(?:no|without|exclude|disable|omit) (?:an? |the |any )?(?:live |group |team |private )?chat rooms?',text):return False
 if has(r'(?:activity|posts?|news) feed',text):return False
 text=editor_roles(text)
 if prose_list(text):return True
 if has(r'editor for (?:the |my |our )?(?:captions?|subtitles?|books?|poetry|poems?|lyrics?|screenplays?|translations?|chapters?|documents?|manuscripts?)\b(?=$|[,.!;]| (?:and|with|in|for|while|alongside|using|on|from|through)\b)',text):return True
 if has(r'(?:captions?|subtitles?|books?|poetry|poems?|lyrics?|screenwriting|screenplays?|translation) editor',text):return True
 if has(r'(?:edit|revise|draft|write|compose|rewrite) (?:(?:the|a|an|their|my|each) )?(?:captions?|subtitles?|poems?|lyrics?|screenplays?)(?=$|[,.!;]| (?:and|with|in|for|while|alongside|using|on|from|through)\b)',text):return True""")
 data[n]=(s[:a]+Path('roles.py').read_text()+'\n'+t+s[b:]).encode()
if Path('test_rooms.py').exists():data['test_rooms.py']=Path('test_rooms.py').read_bytes()
dest='UX-Instinct-v2.17.55-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
