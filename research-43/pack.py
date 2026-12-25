"""Create a local, offline review archive. Never run inference here."""
from pathlib import Path
import sys,zipfile,hashlib,json,subprocess,tempfile
root=Path(__file__).resolve().parent
read=lambda p:json.loads(p.read_text(encoding='utf8'))
sha=lambda b:hashlib.sha256(b).hexdigest()
round_no='43'
count=8 if round_no=='40' else 12
archive=root/f'UX-Instinct-Round-{round_no}.zip'
def run(where,*scripts):
 for script in scripts:
  print(script,flush=True)
  subprocess.run([sys.executable,'-X','utf8',script+'.py'],cwd=where,check=True)
def bundle():
 run(root,'review','report','conflict_review','evidence')
 audit=read(root/'audit.json')
 assert len(audit)==len(read(root/'plan.json')) and all(d['verified'] for d in audit)
 assert len(read(root/'metrics.json'))==count
 entries=set('tom-check.png tom-after-fit.png same-phrase.csv Conflict.html Review.html Results.html README.md findings.md protocol.md outcomes.csv supplemental.csv metrics.json audit.json review.template.html report.template.html harness.html freeze.json'.split())
 entries.update(read(root/'freeze.json')['files'])
 entries.update(n.name for n in root.glob('*.py') if n.stem not in ['freeze','template','infra','desk','ballot_check','kit','observe','refresh'])
 entries.update(n.name for n in root.glob('*-results.json') if 'partial' not in n.name)
 for a in audit:
  s=Path(a['file']).stem
  for ext in ['.html','.json','390.png','1280.png']:entries.add('pilot/'+s+ext)
  entries.add(s+'-actions.json')
  if s.startswith('beacon'):entries.update([s+'-keys.json',s+'-cold.json'])
  if s.startswith('prism'):entries.add(s+'-retina.json')
  if (root/(s+'-layout.json')).exists():entries.add(s+'-layout.json')
 entries.update(n.name for n in root.glob('liner-*-collision.json'))
 entries.update(n.name for n in root.glob('kinetic-*-prefit.json'))
 entries.update(n.name for n in root.glob('kinetic-*-footprint.json'))
 entries.add('footprint.csv')
 entries.update(n.name for n in root.glob('liner-*-preselect.json'))
 entries.update('release/'+k for k in read(root/'manifest.json')['files'])
 files={k:(root/k).read_bytes() for k in sorted(entries)}
 for k,v in files.items():
  assert b'C'+b':\\Users\\' not in v and b'C'+b':/Users/' not in v,k
 files['checksums.json']=json.dumps({k:sha(v) for k,v in files.items()},indent=2).encode()
 with tempfile.TemporaryDirectory() as td:
  out=Path(td)/archive.name
  with zipfile.ZipFile(out,'w') as z:
   for k,v in files.items():z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
  unpack=Path(td)/'clean'
  with zipfile.ZipFile(out) as z:z.extractall(unpack)
  assert all((unpack/k).read_bytes()==v for k,v in files.items())
  run(unpack,'review','report','conflict_review','evidence')
  for k in ['same-phrase.csv','Conflict.html','Review.html','Results.html','outcomes.csv','supplemental.csv','metrics.json','audit.json']:assert (unpack/k).read_bytes()==files[k],k
  import re
  for template in ['report.template.html','review.template.html']:
   for href in re.findall('href="(.*?)"',(unpack/template).read_text(encoding='utf8')):assert (unpack/href).exists(),href
  run(unpack,'verify','reopen','report_check','check_conflict')
  archive.write_bytes(out.read_bytes())
  (root/'checked.json').write_bytes((unpack/'checked.json').read_bytes())
  print(archive.name,len(files),archive.stat().st_size,sha(archive.read_bytes()),flush=True)
if __name__=='__main__':bundle()
