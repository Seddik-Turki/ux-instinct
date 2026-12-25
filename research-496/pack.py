from pathlib import Path
import hashlib,zipfile
sha=lambda b:hashlib.sha256(b).hexdigest()
src=Path('../research-494/UX-Instinct-v2.18.29-candidate.zip')
assert sha(src.read_bytes())=='2b3717650058cf90ce5095f538c2cc41a6ec8745195d09a4a3d78b34027f3fd6'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 j=s.index('\n return cue',s.index("    extra=' Cancel Send if the room"))
 data[k]=(s[:j].rstrip()+'\n'+Path('scope.py').read_text().rstrip()+s[j:]).encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.29 candidate',b'2.18.30 candidate')
data['test_composer_history.py']=Path('test_composer_history.py').read_bytes()
data['ux-instinct/references/commands.md']+=b"""
After a confirmed send, try a new draft by typing and by pasting. Undo twice, redo and reopen. Allow normal edit grouping but the sent words must never return to the draft. When replacing an emptied textarea, preserve labels, handlers and focus if it was focused. Leave newer typing, failed sends and pending composition intact.
"""
dest=Path('UX-Instinct-v2.18.30-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(sha(dest.read_bytes()))
