from followup import *
assert read(root/'followup-freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
for sub in ['package','ux-instinct/scripts']:
 assert data[sub+'/library.json']==Path('durable/library.json').read_bytes()
 data[sub+'/route.py']=Path('durable/route.py').read_bytes()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.2 candidate',b'2.17.3 candidate').replace(b'## Editor autosave candidate',b'''## Messaging recovery candidate

With --inline the chat + outbox combination adds a reminder for conflicting drafts. A new tab needs access to the confirmed alternatives after the original tabs close. For cancellation keep the other tab's newer text. Keep the ordinary composer uncluttered. Inspect a fresh session as well as a page reload. The default detailed path stays unchanged.

## Editor autosave candidate''')
data['test_inline_message.py']=('''import unittest
from package import route
class Messaging(unittest.TestCase):
 def test_messaging(self):
  q='''+repr(prompt('radio'))+'''
  h=route.guidance(q,True)
  for cue in ('new tab','only on conflict','cancel adopts','intentional repeats','preedit'):
   self.assertIn(cue,h)
  self.assertIn("checks ",route.guidance(q))
  self.assertNotIn("old session ID",route.guidance("Build a 3D room planner. Drag furniture across the floor.",True))
''').encode()
dest='UX-Instinct-v2.17.3-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for q,h in [(prompt('radio'),get(root/'followup.txt').strip())]+[(get(root.parent/f'research-{i}/brief.txt').strip(),get(root.parent/f'research-{i}/proposed.txt').strip()) for i in (88,89)]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=q,encoding='utf8').strip()==h

