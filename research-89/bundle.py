from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
for sub in ['package','ux-instinct/scripts']:
 assert data[sub+'/library.json']==Path('candidate/library.json').read_bytes()
 data[sub+'/route.py']=Path('candidate/route.py').read_bytes()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.1 candidate',b'2.17.2 candidate').replace(b'## 3D guidance candidate',b'''## Editor autosave candidate

With --inline, the editor + edits + versions route now advises saving only the changed document and avoiding stale collection writes. This was tested with edits to separate manuscripts in two tabs. Same-document conflicts need separate validation. The detailed default is unchanged.

## 3D guidance candidate''')
data['test_inline_tabs.py']=('''import unittest
from package import route
class Tabs(unittest.TestCase):
 def test_separate_documents(self):
  q='''+repr(prompt('folio'))+'''
  h=route.guidance(q,True)
  self.assertIn("changed document",h)
  self.assertIn("IME preedit",h)
  self.assertIn("checks ",route.guidance(q))
  self.assertNotIn("stale collection",route.guidance("Build a 3D room planner. Drag furniture across the floor.",True))
''').encode()
dest='UX-Instinct-v2.17.2-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for q,h in [(prompt('folio'),get(root/'proposed.txt').strip())]+[(get(root.parent/f'research-{i}/brief.txt').strip(),get(root.parent/f'research-{i}'/f).strip()) for i,f in [(84,'context.txt'),(88,'proposed.txt')]]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=q,encoding='utf8').strip()==h

