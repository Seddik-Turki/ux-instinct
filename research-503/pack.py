from pathlib import Path
import hashlib,zipfile,ast
sha=lambda b:hashlib.sha256(b).hexdigest()
src=Path('../research-496/UX-Instinct-v2.18.30-candidate.zip')
assert sha(src.read_bytes())=='e7023f72bc3ddfde4761568bdddf1a5b640278769a6c794464334de39c77c8a9'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 old="    if len(cue+full)<=LIMIT:cue+=full\n    elif len(cue+extra)<=LIMIT:cue+=extra"
 assert s.count(old)==1
 history=next(x.strip().split("=",1)[1] for x in s.splitlines() if x.startswith("     history=' When clearing a confirmed send"))
 new="""    if not re.search(r'\\b(?:cancel|abort|discard|invalidate|drop|reset|stop)\\b[^.!?]{0,60}\\b(?:blur|hidden|focus loss|losing focus|switch(?:es|ing)? tabs?|tab switch|leave|leaving|hiding)\\b|\\b(?:blur|focus loss|tab switch)\\b[^.!?]{0,32}\\b(?:cancels?|aborts?|invalidates?|stops?)\\b',msg,re.I):
     stable=full+' Tab switch alone keeps the press. Send once only on a matching click. Cancel on pointercancel or outside release.'
     if len(cue+stable)+HISTORY_LENGTH<=LIMIT:full=stable
"""+old
 data[k]=s.replace(old,new.replace('HISTORY_LENGTH',str(len(ast.literal_eval(history))))).encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.30 candidate',b'2.18.31 candidate')
for k in ['package/library.json','ux-instinct/scripts/library.json']:
 line=b'When prepending history, preserve a visible message ID and pixel offset after layout.'
 assert data[k].count(line)==1
 prior=b'Keep conversation context and Send reachable on short screens. Follow incoming messages only near the bottom. '+line
 fresh=b'Keep context and Send on short screens. Follow only near bottom. On prepend preserve visible message ID and pixel offset after layout. Keep jump controls clear of messages.'
 assert prior in data[k] and len(fresh)<=len(prior)
 data[k]=data[k].replace(prior,fresh)
data['test_idle_press.py']=Path('test_idle_press.py').read_bytes()
data['ux-instinct/references/commands.md']+=b"""
For a jump-to-latest control, inspect the feed at phone and split widths with an expanded composer. If the button covers words, try putting it between the feed and the composer while visible. Compare reading space, scroll position and the same messages before and after. Keep the draft when jumping. Do not introduce an extra control just to meet this check.
"""
dest=Path('UX-Instinct-v2.18.31-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(sha(dest.read_bytes()))
