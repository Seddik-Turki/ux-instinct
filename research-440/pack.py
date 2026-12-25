from pathlib import Path
import hashlib,zipfile
prev=Path('../research-436')
archive=next(prev.glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='a51df2dd2d97950e5456adf2dc423254e9fc0a3aa64ad48e34662f3437168104'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
src=prev/'candidate/route.py'
s=src.read_text(encoding='utf8')
old='Test restored Send and single-line Enter. Respect multiline and IME.'
new='Bind Send click directly. Test restored Send & single-line Enter. Honor multiline/IME.'
assert s.count(old)==2
s=s.replace(old,new).replace('Test restored Send & one-line Enter. Respect IME.', 'Bind Send click. Test restored Send & one-line Enter. Honor IME.')
start=s.index("cue+=' Prefix SVG IDs. Bind Send click directly.")
end=s.index(chr(10),start)
part=s[start:end].replace('Isolate native Undo per field/project via titled srcdoc. Match style.', 'Native Undo per field/project. Styled titled srcdoc.')
s=s[:start]+part+s[end:]
Path('candidate/route.py').write_text(s,encoding='utf8')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k].decode()==src.read_text(encoding='utf8')
 data[k]=s.encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.14 candidate',b'2.18.15 candidate')
data['ux-instinct/references/commands.md']+=b'\n\n'+Path('changes.md').read_bytes()
data['test_composer_button.py']=Path('test_composer_button.py').read_bytes()
dest=Path('UX-Instinct-v2.18.15-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
