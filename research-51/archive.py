"""Publish only a verified local study archive after the full cohort is measured."""
from pathlib import Path
import sys,zipfile,hashlib,tempfile,json,subprocess,csv
root=Path(__file__).resolve().parent
sha=lambda v:hashlib.sha256(v).hexdigest()
read=lambda file:json.loads((root/file).read_text(encoding='utf8'))
def run(base,n):
 print(n,flush=True)
 subprocess.run([sys.executable,'-X','utf8',n+'.py'],cwd=base,check=True)
def regenerate(base):
 for n in ['review','refresh','messages','insights']:run(base,n)
def bundle():
 regenerate(root)
 audit=read('audit.json')
 assert len(audit)==len(read('plan.json'))==27 and all(r['verified'] for r in audit)
 assert len(read('metrics.json'))==12
 assert len(list(csv.DictReader((root/'outcomes.csv').open())))==40
 assets='Start.html Messages.html Conflict.html Ballots.html Insights.html Review.html Results.html reach.csv outcomes.csv supplemental.csv additional.csv metrics.json audit.json'.split()
 entries=set(assets+['README.md','protocol.md','findings.md','review.template.html','report.template.html','harness.html','freeze.json','manifest.json'])
 entries.update(read('freeze.json')['files'])
 entries.update('release/'+k for k in read('manifest.json')['files'])
 entries.update(p.name for p in root.glob('*.py') if p.name not in ('freeze.py','observe.py'))
 for item in audit:
  name=Path(item['file']).stem
  entries.update('pilot/'+name+x for x in ['.html','.json','390.png','1280.png'])
  entries.update(name+x for x in ['-actions.json','-layout.json','-reach.json'])
  if name.startswith('relay'):
   entries.update(name+x for x in ['-jump.json','-cross.json'])
   if 'draft' not in name:entries.update(name+'-'+k+'-snapshot.json' for k in ['draft-first','send-first'])
  if name.startswith('folio'):entries.add(name+'-lag.json')
  if name.startswith('burr'):entries.add(name+'-density.json')
 entries.update(p.name for p in root.glob('*.json') if 'before-' in p.name or 'unresolved-' in p.name)
 entries.update(['fit-check.log','reset.log','history.log','reply-retest.log'])
 files={'research-51/'+n:(root/n).read_bytes() for n in sorted(entries)}
 for k in 'Compare.html README.md runs.json experiment.py check.py intervention.html intervention.json test.log verify.log'.split():
  files['research-52/'+k]=(root.parent/'research-52'/k).read_bytes()
 for k,v in files.items():assert b'C'+b':\\Users\\' not in v and b'C'+b':/Users/' not in v,k
 files['checksums.json']=json.dumps({k:sha(v) for k,v in files.items()},indent=2).encode()
 with tempfile.TemporaryDirectory() as tmp:
  path=Path(tmp)/'all.zip'
  with zipfile.ZipFile(path,'w') as z:
   for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
  folder=Path(tmp)/'replay'
  with zipfile.ZipFile(path) as z:z.extractall(folder)
  assert all((folder/k).read_bytes()==v for k,v in files.items())
  base=folder/'research-51'
  regenerate(base)
  for k in assets:assert (base/k).read_bytes()==files['research-51/'+k],k
  for n in ['desk','verify','report_check','ballot_check','reopen','saved_check','message_check']:run(base,n)
  run(folder/'research-52','check')
  dest=root/'UX-Instinct-Round-51.zip'
  if dest.exists():assert dest.read_bytes()==path.read_bytes()
  else:dest.write_bytes(path.read_bytes())
  print(dest.name,len(files),dest.stat().st_size,sha(dest.read_bytes()),flush=True)
if __name__=='__main__':bundle()
