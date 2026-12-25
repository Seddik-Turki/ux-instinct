from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
route=get(root/'candidate/route.py')
for sub in ['package','ux-instinct/scripts']:
 assert data[sub+'/library.json']==(root/'candidate/library.json').read_bytes()
 data[sub+'/route.py']=route.encode()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.8 candidate',b'2.17.9 candidate').replace(b'## Independent saves in local workspaces',b'''## Draft identity and committed input

The local mixed workspace reminder now requires a stable visible draft from activation through submission. Check mouse down, loss of focus, release, keyboard navigation to Send, and a second tab with newer unsent text. Verify the actual delivered text and the draft after reopening. Test confirmed composition before leaving the field. This is an experimental candidate evaluated with synthetic messages in Edge.

## Independent saves in local workspaces''')
q=prompt('cue')
h=get(root/'proposed.txt').strip()
prior=get(root.parent/'research-99/proposed.txt').strip()
assert repr(prior).encode() in data['test_inline_documents.py']
data['test_inline_documents.py']=data['test_inline_documents.py'].replace(repr(prior).encode(),repr(h).encode())
data['test_send_revision.py']=('''import unittest
from package import route
class Identity(unittest.TestCase):
 def test_revision(self):
  q='''+repr(q)+'''
  for brief in [q,q.replace('standalone','')]:
   h=route.guidance(brief,True)
   for msg in ['compositionend','visible draft revision','keyboard activation','pointerdown','newer drafts','unique ID']:
    self.assertIn(msg,h)
   self.assertLessEqual(len(h),1450)
  self.assertNotIn('pointerdown',route.guidance(q.replace('localStorage','sessionStorage'),True))
''').encode()
dest='UX-Instinct-v2.17.9-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for x,expected in [(q,h)]+[(get(root.parent/f'research-{i}/brief.txt').strip(),get(root.parent/f'research-{i}'/('followup.txt' if i==91 else 'revised.txt' if i==98 else 'proposed.txt')).strip()) for i in (88,89,91,98)]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=x,encoding='utf8').strip()==expected

