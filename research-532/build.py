from pathlib import Path
import zipfile,hashlib
src=Path('../research-529/UX-Instinct-v2.18.40-candidate.zip')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='57eb77b9a986d2270522b7a12fb8dacdc8af059828e2822f9f636ebb428bce62'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
old=b' Keep the conversation prominent. Check phone icons render. Keep any jump button clear of messages and reactions as the thread scrolls.'
new=b' At 680x360 fit a message + last draft line. Reserve composer row. Check icons. Keep jump button clear of messages and reactions.'
assert len(new)<=len(old)
for k in ('package/route.py','ux-instinct/scripts/route.py'):
 assert data[k].count(old)==1
 data[k]=data[k].replace(old,new)
for k in ['INSTALL.md','README.md']:
 data[k]=data[k].replace(b'2.18.40 candidate',b'2.18.41 candidate').replace(b'The default lookup and the portable review reference are unchanged.',b'The default lookup is unchanged. The inline room draft check now tests the last line and a thread message together at 680 x 360. The portable review also checks for a focused editor outside the viewport.')
k='ux-instinct/references/visual-review.md'
s=data[k].decode().replace('and wholly offscreen elements','and most wholly offscreen elements')
a=s.index('### Chat on a short screen')
b=s.index('### ',a+5)
data[k]=(s[:a]+Path('note.md').read_text(encoding='utf8')+'\n\n'+s[b:]).encode()
data['ux-instinct/scripts/visual-probe.js']=Path('visual-probe.js').read_bytes()
data['test_chat_height.py']=b"""import unittest
from package import route
class Height(unittest.TestCase):
 def test_active(self):
  for q in ['Build a team chat with shared drafts across tabs.', 'Build a messaging app for a studio.']:
   msg=route.guidance(q,True)
   for phrase in ['680x360','last draft line','Reserve composer row','Scroll draft to end only if already there','jump button clear','4.5:1']:self.assertIn(phrase,msg)
   self.assertLessEqual(len(msg),1450)
 def test_skip(self):
  for q in ['Document an existing messaging app.', 'Create a poster.', 'Build a cart with bulk actions.', 'Implement backend message storage.']:
   self.assertNotIn('Reserve composer row',route.guidance(q,True) or '')
"""
dest=Path('UX-Instinct-v2.18.41-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())

