from pathlib import Path
import zipfile,hashlib
src=Path('../research-528/UX-Instinct-v2.18.39-candidate.zip')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='76aadb0e1c940306a8008daa6077d76deef3a55a49c1846e0e511bc1ae245012'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ('package/route.py','ux-instinct/scripts/route.py'):
 s=data[k].decode()
 anchor="  elif extra.startswith(' Tab at 680x360.') and len(cue)+len(specific_short := ' Tab at 680x360. Fit model + slider.')<=LIMIT:cue+=specific_short"
 assert s.count(anchor)==1
 data[k]=s.replace(anchor,anchor+"""
  if extra or ('Fit model + slider.' in cue and 'Arrow keys nudge.' in cue):
   note=' Check small text contrast >=4.5:1. Keep visual hierarchy.'
   if len(cue+note)<=LIMIT:cue+=note
   else:
    # Retain the same undo order, remote-edit guard and recovery checks.
    short=' Small text 4.5:1+.'
    compact=cue
    for old,new in [
     ('Test immediate Ctrl+Shift+Z x2: restore then typing.', 'immediate Ctrl+Shift+Z x2: restore, typing.'),
     ('Preserve remote edits or stop.', 'Keep remote edits or stop.'),
     ('Sync tabs by project/field/part.', 'Sync tabs/project/field/part.'),
    ]:
     if len(compact+short)<=LIMIT:break
     compact=compact.replace(old,new)
    if len(compact+short)<=LIMIT:cue=compact+short""").encode()
for k in ['INSTALL.md','README.md']:
 data[k]=data[k].replace(b'2.18.39 candidate',b'2.18.40 candidate').replace(b'The automatic prompt remains unchanged.',b'The inline hook adds a small-text contrast check for room drafts and hinged controls when space permits. It preserves the 1,450 character limit. The default lookup and the portable review reference are unchanged.').replace(b'The inline prompts are unchanged from 2.18.37.',b'These diagnostics remain optional.')
data['test_small_text.py']=Path('checks.py').read_bytes()
dest=Path('UX-Instinct-v2.18.40-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())


