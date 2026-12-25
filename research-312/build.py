from pathlib import Path
import zipfile,hashlib
base=Path('../research-309')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='6eb471167e152ef0e56b5b414e972782b3239d1d1d53a8aedd86ddc85deee121'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.72 candidate',b'2.17.73 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a='def guidance(msg,inline=False,script=None):'
 assert s.count(a)==1
 s=s.replace(a,a+"""
 cue=compose_guidance(msg,inline,script)
 if inline and 'both drafts selectable' in cue:
  follow=cue.replace('Type without clicking.', 'Type without clicking. Never autofill alternatives on Send.')
  if len(follow)<=LIMIT:return follow
 return cue

def compose_guidance(msg,inline=False,script=None):""")
 data[k]=s.encode()
k='ux-instinct/references/continuity.md'
a=b'Keep unsaved edits recoverable.'
assert data[k].count(a)==1
data[k]=data[k].replace(a,a+b' After sending one of two conflicting chat drafts, start with an empty composer. Keep the other draft available by explicit choice. Never append new typing to it automatically. Send the older version, immediately type a short second message, undo and redo the typing, then send. Verify the transcript contains those two messages exactly once and no text from the unused draft. Reopen and recover that draft separately.')
data['test_copy.py']+=b"""
 def test_conflict_send(self):
  q='Build a studio desk with collections. Edit the product description and chat with the potter per collection. Include prices and an offline switch. Use localStorage as a simulated backend. Return standalone HTML.'
  h=route.guidance(q,True)
  for part in ['Never autofill alternatives on Send.', 'Persist chosen ID even unchanged.', 'Focus before await.']:
   self.assertIn(part,h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('autofill alternatives',route.guidance('Edit a local document. No messaging.',True))
"""
for f in base.glob('*.py'):
 if f.name!='build.py':
  out=f.read_text(encoding='utf8').replace('309','312').replace('306','309')
  Path(f.name).write_text(out,encoding='utf8')
dest=Path('UX-Instinct-v2.17.73-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
