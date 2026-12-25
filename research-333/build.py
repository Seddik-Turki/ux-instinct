from pathlib import Path
import hashlib,zipfile
base=Path('../research-332')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='f169ecc02374515f135f0baefa177593f7115796ba5ca260fe21337325de923f'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.78 candidate',b'2.17.79 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a='and (local_prose_target(text) or has(r"articles?",text)):'
 assert s.count(a)==1
 s=s.replace(a,"and prose_list(text):")
 a='  if len(remote)<=LIMIT:return remote'
 assert s.count(a)==1
 s=s.replace(a,"""  if len(remote)>LIMIT:
   remote=remote.replace("Keep hierarchy and alternatives.","Keep hierarchy and options.").replace('Label chart axes and units. Keep values readable without hover.', 'Label chart axes and units. No hover-only UI.')
"""+a)
 a=' if local_prose_target(text):return True'
 assert s.count(a)==1
 s=s.replace(a,r""" # Match writing itself, not metadata. Require an explicit editing verb and a complete object.
 if has(r'local ?storage|indexeddb|browser storage',text) and has(r'standalone|single.file',text) and has('html',text):
  body=r'(?:[\w-]+ (?:body|wording)|(?:wall|object|museum|exhibit) label text|abstracts?|(?:running |live )?commentary)'
  for m in re.finditer(r'\b(?:(?:edit|write|update|rewrite|draft|revise|compose|maintain|change) (?:(?:their|the|our|each|an?|its) )?'+body+r'|make (?:(?:the|our|each|its) )?'+body+r' editable)(?=$|[.,;!?]| (?:and|while|with|alongside)\b)',text):
   if not re.search(r'\b(?:read.only|never|cannot|without|not|no|automatically|do not|prevent|how to|disable|avoid|instead of|don.t|can.t)(?: \w+){0,3} $',text[:m.start()]) and not has(r'request body|response body|email body|message body|human body|html body|page body|form body|document body style|button wording|error wording|label wording',m[0]):
    return True
"""+a)
 s=s.replace('(?:titles?|names?|labels?|tags?|colou?rs?|fonts?|length|count|layout|style|metadata|', '(?:titles?|names?|file ?names?|labels?|tags?|colou?rs?|fonts?|length|count|layout|style|metadata|')
 a="  if has(r'messages?|profile|bio|of"
 assert s.count(a)==1
 s=s.replace(a,"  if has(r'(?:request|response|message|email|form|html|page|human) body',clause):continue\n"+a)
 data[k]=s.encode()
data['test_copy.py']+=b"""
 def test_dashboard_mix(self):
  prefix='Build an editorial dashboard with project chat. Editors can '
  end='. Add an offline switch. Store everything in IndexedDB. Return a standalone HTML page.'
  cue=route.guidance(prefix+'revise each abstract'+end,True)
  self.assertIn('Also on remote Send.',cue)
  self.assertIn('axes and units',cue)
  self.assertIn('Clear on queue commit.',cue)
  self.assertLessEqual(len(cue),1450)
  for no in ['edit the abstract title','edit the abstract deadline','edit a button wording','edit the request body','never revise an abstract']:
   self.assertNotIn('Also on remote Send.',route.guidance(prefix+no+end,True))
"""
for f in base.glob('*.py'):
 if f.name!='build.py':
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('332','333').replace('331','332'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.79-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
