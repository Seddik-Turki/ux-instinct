from pathlib import Path
import hashlib,zipfile
sha=lambda b:hashlib.sha256(b).hexdigest()
src=Path('../research-489/UX-Instinct-v2.18.28-candidate.zip')
assert sha(src.read_bytes())=='428fff2216b864a882ea56a9119f1e107f3c877a56a2ec1f005eb7bf35ef9f99'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 i=s.index("   extra=' Cancel Send if the room")
 j=s.index('\n return cue',i)
 assert s[i:j].count('\n')==1
 data[k]=(s[:i]+Path('scope.py').read_text().rstrip()+s[j:]).encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.28 candidate',b'2.18.29 candidate')
data['test_revision.py']=Path('test_revision.py').read_bytes()
ref='ux-instinct/references/commands.md'
data[ref]+=b"""
Repeat with the second tab changing the draft and then retyping the original words. Check the revision even when the text matches. If a remote update clears the pointer press record, a later pointer click must stop. Never substitute the current revision for a missing one. Preserve separate keyboard and assistive activation. Test an idle peer too, so canceling every interrupted click cannot mask the bug.
"""
dest=Path('UX-Instinct-v2.18.29-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(sha(dest.read_bytes()))
