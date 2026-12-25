from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
for sub in ['package','ux-instinct/scripts']:
 assert data[sub+'/library.json']==Path('candidate/library.json').read_bytes()
 data[sub+'/route.py']=Path('candidate/route.py').read_bytes()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.3 candidate',b'2.17.4 candidate').replace(b'## Editor autosave candidate',b'''## Mixed editor and chat candidate

For a project with a prose editor, versions, chat and an outbox, inline guidance covers text ownership across rooms and after sending. Check a switch followed by undo and redo in separate fields. Default detailed guidance is unchanged.

## Messaging recovery candidate''')
data['test_inline_mixed.py']=('''import unittest
from package import route
class Mixed(unittest.TestCase):
 def test_mixed(self):
  q='''+repr(prompt('cue'))+'''
  self.assertIn('distinct text controls', route.guidance(q,True))
  self.assertIn('checks ',route.guidance(q))
  self.assertNotIn('distinct text controls',route.guidance('Build a cast chat with offline sending.',True))
''').encode()
dest='UX-Instinct-v2.17.4-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for q,h in [(prompt('cue'),get(root/'proposed.txt').strip()),(get(root.parent/'research-91/brief.txt').strip(),get(root.parent/'research-91/followup.txt').strip())]+[(get(root.parent/f'research-{i}/brief.txt').strip(),get(root.parent/f'research-{i}/proposed.txt').strip()) for i in (88,89)]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=q,encoding='utf8').strip()==h

