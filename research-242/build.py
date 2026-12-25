from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-239').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='fda2f109c7644967716337a2b8c097ddf525fd77d31fd3ceeb5450a236dcc1ab'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.53 candidate',b'2.17.54 candidate')
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[n].decode()
 a=s.index('def local_editors(')
 b=s.index('def field_guidance(',a)
 t=s[a:b]
 for old,new in [
 ('Keep the existing design. For new UI, finish the visual draft and main flow first. Then test UX.', 'Preserve design. Draft new UI and main flow before UX checks.'),
 ('Undo each, redo both via browser Undo and shortcuts separately.', 'Undo and redo both via browser Undo and shortcuts separately. Save prose unchanged and edited. Keep chat draft and Redo.'),
 ('Save changed fields on close too.', 'Save only changed fields, even on close.'),
 ('Keep the focal point, hierarchy and usable alternatives intact.', 'Keep hierarchy and alternatives.'),
 ('IME cancel adopts newer drafts across tabs.', 'IME cancel adopts newer tab drafts.')]:
  assert t.count(old)==1
  t=t.replace(old,new)
 data[n]=(s[:a]+t+s[b:]).encode()
n='ux-instinct/references/continuity.md'
data[n]=data[n].replace(b'## Conversations\n',b'''## Conversations

When a conversation shares a workspace with another editor, save only the fields that changed. Preserve the live composer, selection and per-conversation history across unrelated saves. A full rerender can keep visible text while losing Undo. Avoid resetting an unchanged input value.

Type an unsent phrase. Open a sibling editor and save unchanged. Undo in chat should clear just the phrase and Redo should restore it exactly once. Repeat after editing the sibling. Then undo the phrase first, edit the sibling, and redo in chat. Verify the other edit survives, the chat stays private and the restored draft reopens in the right conversation where persistence is expected. Never restore a draft that was successfully sent.
''')
if Path('test_sibling.py').exists():data['test_sibling.py']=Path('test_sibling.py').read_bytes()
dest='UX-Instinct-v2.17.54-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
