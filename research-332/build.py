from pathlib import Path
import hashlib,zipfile
base=Path('../research-331')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='fed03dd09a16b802da12a846098e1e5171367b38a88ce4c8059975a7f91b0c3e'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.77 candidate',b'2.17.78 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a=' # A browser store used as the only backend still describes a local UI.'
 assert s.count(a)==1
 s=s.replace(a,r""" # An offline toggle does not ask for workspace switching.
 text=re.sub(r'\b(?:a |the )?(?:switch|toggle) for offline mode\b','offline switch',text)
"""+a)
 a=" if anchor in cue and 'Queue once per project' in cue and 'localstorage' in msg.lower():"
 assert s.count(a)==1
 s=s.replace(a,r""" if anchor in cue and 'Queue once per project' in cue and 'indexeddb' in text and 'both drafts selectable' in cue and local_prose_target(text):
  # Keep local transaction timing explicit for asynchronous stores.
  alternate=local_editors(cue).replace('Clear on enqueue.', 'Clear on queue commit.')
  if len(alternate)<=LIMIT:return alternate
"""+a)
 a='def local_prose_target(text):'
 s=s.replace(a,Path('patch.txt').read_text(encoding='utf8')+'\n'+a)
 s=s.replace(' # An offline toggle does not ask for workspace switching.', ' text=editorial_action(text)\n # An offline toggle does not ask for workspace switching.')
 s=s.replace(' # Tutorial content inside an editor', ' text=editorial_action(text)\n # Tutorial content inside an editor')
 s=s.replace('def field_guidance(msg,ids,stage):','def field_guidance(msg,ids,stage):\n msg=editorial_action(msg.lower())')
 s=s.replace('and local_prose_target(text):','and (local_prose_target(text) or has(r"articles?",text)):')
 s=s.replace("course|content|copywriter',text):return False", "course|content|copywriter|workspace|chat|messaging',text):return False")
 data[k]=s.encode()
for f in base.glob('*.py'):
 if f.name!='build.py':
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('331','332').replace('326','331'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.78-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
