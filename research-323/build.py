from pathlib import Path
import zipfile,hashlib
base=Path('../research-318')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='ffd6468f6ace369248bc428ea0bd658625865fc291e6f4223b425a8201856032'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.74 candidate',b'2.17.75 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a=next(x for x in s.splitlines() if 'Sync clean focused fields' in x)
 assert s.count(a)==1
 s=s.replace(a,a+"""
  remote=compact.replace('Test both via browser Undo and shortcuts separately.', 'Test browser Undo and shortcuts separately.').replace('Test controls at short heights.', 'Test short heights.')
  remote=remote.replace('rebind handlers.', 'rebind handlers. Also on remote Send.')
  if len(remote)<=LIMIT:return remote
""")
 data[k]=s.encode()
k='ux-instinct/references/continuity.md'
a=b'Retire the previous revision from local Undo and Redo.'
assert data[k].count(a)==1
data[k]=data[k].replace(a,a+b' When another tab sends a shared draft, apply the local send history reset in every clean composer that adopts the change. A queued send can clear the draft before its final receipt arrives. Changing the textarea value alone can leave stale native redo history. If necessary replace and rebind the input inside its existing frame, preserving focus only if active. Test Undo twice and Redo twice after typing a new message without clicking. Reopen and verify one sent copy and only the new draft.')
data['test_copy.py']+=b"""
 def test_remote_enqueue(self):
  q='Build a studio desk with collections. Edit the product description and chat with the potter per collection. Include prices and an offline switch. Use localStorage as a simulated backend. Return standalone HTML.'
  h=route.guidance(q,True)
  self.assertIn('rebind handlers. Also on remote Send.',h)
  self.assertNotIn('Also on remote Send.',route.guidance(q+' Single tab only.',True))
  self.assertLessEqual(len(h),1450)
"""
for f in base.glob('*.py'):
 if f.name!='build.py':
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('318','323').replace('312','318'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.75-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
