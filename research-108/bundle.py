from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
for sub in ['package','ux-instinct/scripts']:
 for name in ['route.py','library.json']:data[sub+'/'+name]=(root/'candidate'/name).read_bytes()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.11 candidate',b'2.17.12 candidate').replace(b'## Reversible document history',b'''## Concurrent drafts

Keep each nonempty composer stable while another tab edits the same room. Capture the visible draft revision at press or keyboard activation. During a held press, inspect the composer before release as well as the final transcript. Verify the newer unsent draft in a fresh tab.

## Reversible document history''')
h=get(root/'proposed.txt').strip()
prev=get(root/'packaged.txt').strip()
assert repr(prev).encode() in data['test_inline_documents.py']
data['test_inline_documents.py']=data['test_inline_documents.py'].replace(repr(prev).encode(),repr(h).encode())
data['test_storage_events.py']=("""import unittest
from package import route
q="""+repr(prompt('cue'))+"""
class StorageEvents(unittest.TestCase):
 def test_protect(self):
  for v in [q,q.replace('standalone',''),q.replace('saved versions','revision history')]:
   h=route.guidance(v,True)
   for phrase in ['nonempty drafts','storage events','pointerdown','keyboard activation','unique ID','stable room ID','Keep newer revisions','before blur']:
    self.assertIn(phrase,h)
   self.assertLessEqual(len(h),1450)
 def test_unrelated(self):
  for v in ['Build a landing page','Build a chat feed',q.replace('localStorage','sessionStorage')]:
   self.assertNotIn('nonempty drafts',route.guidance(v,True))
""").encode()
exec(get(root.parent/'research-107/routed_bundle.py')[get(root.parent/'research-107/routed_bundle.py').index("dest='UX-Instinct"):].replace('2.17.11','2.17.12'))
