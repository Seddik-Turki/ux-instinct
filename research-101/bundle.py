from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
route=get(root/'candidate/route.py')
for sub in ['package','ux-instinct/scripts']:
 assert data[sub+'/library.json']==(root/'candidate/library.json').read_bytes()
 data[sub+'/route.py']=route.encode()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.9 candidate',b'2.17.10 candidate').replace(b'## Draft identity and committed input',b'''## Recovery after all tabs close

In local mixed workspaces, save recoverable drafts by room. A fresh tab must find the latest unsent revision after the original session is gone. Test two rooms, close all tabs and reopen with persisted origin data alone. Then discard one draft and repeat. Keep delivery tied to the visible revision, including when someone else has since saved a newer one.

## Draft identity and committed input''')
q=prompt('cue')
h=get(root/'proposed.txt').strip()
prior=get(root.parent/'research-100/proposed.txt').strip()
assert repr(prior).encode() in data['test_inline_documents.py']
data['test_inline_documents.py']=data['test_inline_documents.py'].replace(repr(prior).encode(),repr(h).encode())
data['test_send_revision.py']=data['test_send_revision.py'].replace(b'newer drafts',b'newer revisions')
data['test_fresh_tab.py']=('''import unittest
from package import route
class FreshTab(unittest.TestCase):
 def test_fresh(self):
  q='''+repr(q)+'''
  for v in (q,q.replace('standalone','')):
   text=route.guidance(v,True)
   self.assertIn('stable room ID',text)
   self.assertIn('fresh tab',text)
   self.assertIn('never session or tab ID',text)
   self.assertLessEqual(len(text),1450)
  self.assertNotIn('stable room ID',route.guidance(q.replace('localStorage','sessionStorage'),True))
''').encode()
dest='UX-Instinct-v2.17.10-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for x,expected in [(q,h)]+[(get(root.parent/f'research-{i}/brief.txt').strip(),get(root.parent/f'research-{i}'/('followup.txt' if i==91 else 'revised.txt' if i==98 else 'proposed.txt')).strip()) for i in (88,89,91,98)]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=x,encoding='utf8').strip()==expected

