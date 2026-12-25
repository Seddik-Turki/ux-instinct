from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-296').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='29dbe216778fcaf6ae5566040ca622d267203e04990ee79775c8405bca3f70bd'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.69 candidate',b'2.17.70 candidate')
a=b'Save keeps both. Fresh tab opens choice.'
b=b'Save keeps both. Persist chosen ID even unchanged. Fresh tab opens choice.'
for k in ['package/route.py','ux-instinct/scripts/route.py','test_resolution.py']:
 assert data[k].count(a)==1
 data[k]=data[k].replace(a,b)
 if k.endswith('route.py'):
  old=b"resolved=text.replace('both drafts selectable on reopen.'"
  assert data[k].count(old)==1
  data[k]=data[k].replace(old,b"resolved=text.replace('Save prose unchanged and edited. ', '').replace('both drafts selectable on reopen.'")
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 for old,new in [
  ('def plan(prompt,entries=None):','def plan(prompt,entries=None,*,matched=None):'),
  (' ids,body=render([h[3] for h in hits],scene,indexed,detail)', ' if matched is not None:matched.update(h[3] for h in hits)\n ids,body=render([h[3] for h in hits],scene,indexed,detail)'),
  ('  ids,_,scene,detail=plan(msg)\n  if not set(ids)', '  matched=set()\n  ids,_,scene,detail=plan(msg,matched=matched)\n  if not set(ids)'),
  ("  if 'charts' in ids and not detail and not scene", "  if ('charts' in ids or ('charts' in matched and {'editor','chat','outbox'}<=set(ids))) and not detail and not scene")]:
  assert s.count(old)==1,old
  s=s.replace(old,new)
 data[k]=s.encode()
k='ux-instinct/references/continuity.md'
a=b'Persist the saved revision per record and field.'
assert data[k].count(a)==1
data[k]=data[k].replace(a,a+b' Choosing a different version changes state even when the text is unchanged. On explicit Save, persist its revision ID before skipping a redundant text write. On fresh open, prefer that ID among current versions over the newest timestamp. Ignore a missing or superseded ID. Keep unsaved edits recoverable. Test by choosing the older draft, saving without typing, closing all tabs and reopening. Check that the newer alternative is still selectable.')
q=Path('../research-295/brief.txt').read_text().strip()
data['test_copy.py']+=f"""
 def test_chosen_revision(self):
  q={q!r}
  for suffix in ['', ' Include a print volume chart.']:
   h=route.guidance(q+suffix,True)
   self.assertIn('Persist chosen ID even unchanged.',h)
   self.assertIn('Fresh tab opens choice.',h)
   self.assertLessEqual(len(h),1450)
   if suffix:self.assertIn('chart axes',h)
  for suffix in [' No storage.', ' Single tab only.',' No drafts.']:
   self.assertNotIn('Persist chosen ID',route.guidance(q+suffix,True))
""".encode()
dest=Path('UX-Instinct-v2.17.70-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
