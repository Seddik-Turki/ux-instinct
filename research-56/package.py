"""Offline review snapshot. No model calls."""
from pathlib import Path
import csv,json,hashlib,zipfile,subprocess,tempfile,sys,re,shutil
root=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def read(f):return json.loads((root/f).read_text(encoding='utf8'))
audit=read('audit.json')
unique={r['original']:r for r in audit}
assert len(audit)==32 and len(unique)==28
assert all(sha((root/f).read_bytes())==v for f,v in read('freeze.json').items())
entries=set('README.md Review.html Conflict.html Ballots.html scores.csv protocol.md audit.json freeze.json delivery.py folio-sol-r2-skill-actions.json checked.json'.split())
for key,r in unique.items():
 f=root.parent/('research-'+str(r['study']))/'pilot'/r['file']
 assert sha(f.read_bytes())==key
 entries.add(key+'/start.json')
 observed=read(key+'/start.json')
 assert all(not v['blank'] for v in observed.values())
 assert r['failed']==any(v['errors'] for v in observed.values())
 if r['failed']:
  for k in ['after.json','request.json','reply.json']:entries.add(key+'/'+k)
  d=json.loads(read(key+'/reply.json')['answer'])
  original=f.read_bytes().decode()
  assert original.count(d['old'])==1
  repaired=original.replace(d['old'],d['new']).encode()
  assert sha(repaired)==r['delivered'] and repaired==(root.parent/'research-55/diagnostic.html').read_bytes()
  assert all(not (v['blank'] or v['errors']) for v in read(key+'/after.json').values())
files={k:(root/k).read_bytes() for k in sorted(entries)}
files['START.html']=b'<!doctype html><html lang=en><meta charset=utf-8><title>Folio</title><meta http-equiv=refresh content="0;url=Review.html"><a href="Review.html">Start review</a></html>'
files['README.txt']=b'Extract everything. Open START.html first, then Conflict.html for saved translations. Export the ballots and keep the filenames for Ballots.html. Use synthetic text only. Read README.md after voting. Included code is for inspection and depends on other local studies. The galleries function offline without it.'
files['checksums.json']=json.dumps({k:sha(v) for k,v in files.items()},indent=2).encode()
for n,v in files.items():
 assert not re.search(rb'C:[/\\]Users[/\\]',v),n
with tempfile.TemporaryDirectory() as tmp:
 dest=Path(tmp)/'review.zip'
 with zipfile.ZipFile(dest,'w') as z:
  for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
 clean=Path(tmp)/'replay'
 with zipfile.ZipFile(dest) as z:z.extractall(clean)
 assert all((clean/k).read_bytes()==v for k,v in files.items())
 shutil.copyfile(root/'ballot_check.py',clean/'ballot_check.py')
 subprocess.run([sys.executable,'-X','utf8','ballot_check.py'],cwd=clean,check=True)
 final=root/'UX-Instinct-Round-56.zip'
 if final.exists():assert final.read_bytes()==dest.read_bytes()
 else:final.write_bytes(dest.read_bytes())
 print(final.name,len(files),final.stat().st_size,sha(final.read_bytes()))

