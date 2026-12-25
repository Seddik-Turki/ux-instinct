from pathlib import Path
import zipfile,hashlib
base=Path('../research-312')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='609106520b0e1e7b707cf8c15485866f6f98bb816da836cc0c06ae8707f17484'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.73 candidate',b'2.17.74 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a="  if len(follow)<=LIMIT:return follow"
 assert s.count(a)==1
 s=s.replace(a,"""  compact=follow.replace('Keep native typing, selection and IME.', 'Native typing, selection and IME.')
  compact=compact.replace('Preserve design. Draft new UI and main flow before UX checks.', 'Draft UI and main flow before UX.')
  compact=compact.replace('Undo and redo both via browser Undo and shortcuts separately.', 'Test both via browser Undo and shortcuts separately.')
  compact=compact.replace('IME cancel adopts newer tab drafts.', 'IME cancel adopts newer tab drafts. Sync clean focused fields across tabs.')
  if len(compact)<=LIMIT:return compact
"""+a)
 data[k]=s.encode()
k='ux-instinct/references/continuity.md'
a=b'A clean editor should see the latest version.'
assert data[k].count(a)==1
data[k]=data[k].replace(a,a+b' Focus alone does not imply an unsaved edit. Track the revision and compare the field against its last synchronized contents. After another tab saves a direct successor or sends a shared draft, reconcile a clean field on storage events and on return. Preserve a still-valid selection and its direction. Do not transfer focus between windows. Retire the previous revision from local Undo and Redo. Defer replacement during composition and keep divergent edits recoverable. Verify by returning to the stale tab, pressing Undo and Redo and reopening both fields.')
data['test_copy.py']+=b"""
 def test_clean_peer(self):
  q='Build a studio desk with collections. Edit the product description and chat with the potter per collection. Include prices and an offline switch. Use localStorage as a simulated backend. Return standalone HTML.'
  h=route.guidance(q,True)
  for part in ['Sync clean focused fields across tabs.', 'Never autofill alternatives on Send.', 'Persist chosen ID even unchanged.','IME cancel adopts newer tab drafts.']:
   self.assertIn(part,h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('Sync clean fields',route.guidance(q+' Single tab only.',True))
"""
for f in base.glob('*.py'):
 if f.name!='build.py':
  out=f.read_text(encoding='utf8').replace('312','318').replace('309','312')
  Path(f.name).write_text(out,encoding='utf8')
dest=Path('UX-Instinct-v2.17.74-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
