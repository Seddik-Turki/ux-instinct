from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-290').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='18b563cd3e8ecb1190c96401adfd1cdb7cdd6e85543bcf9a7a995714415fb5e9'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.67 candidate',b'2.17.68 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py','test_resolution.py']:
 a=b'Save keeps both. Reopen chosen version.'
 assert data[k].count(a)==1
 data[k]=data[k].replace(a,b'Save keeps both. Fresh tab opens choice.')
k='ux-instinct/references/continuity.md'
a=b'A normal Save updates the active version.'
assert data[k].count(a)==1
data[k]=data[k].replace(a,a+b' Persist the saved revision per record and field. A per-tab preview can expire. Open the record in a fresh tab and verify the exact saved text before touching the version picker. A stale tab losing focus must never replace that choice. Keep the picker hidden when there is no conflict.')
q=Path('../research-291/brief.txt').read_text(encoding='utf8').strip()
data['test_resolution.py']+=f"""
 def test_festival(self):
  q={q!r}
  self.assertIn('Fresh tab opens choice.',route.guidance(q,True))
  self.assertNotIn('Fresh tab opens choice.',route.guidance(q+' No storage.',True))
""".encode()
dest=Path('UX-Instinct-v2.17.68-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
