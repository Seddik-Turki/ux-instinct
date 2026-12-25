from pathlib import Path
import json,hashlib,zipfile
root=Path(__file__).resolve().parent
old=root.parent/'research-51'
candidate=root.parent/'research-53'
def put(n,b):
 p=root/n
 if p.exists():assert p.read_bytes()==b,n
 else:p.write_bytes(b)
def read(p):return json.loads(p.read_text(encoding='utf8'))
sha=lambda b:hashlib.sha256(b).hexdigest()
archive='UX-Instinct-v2.13.9-review.zip'
put(archive,(candidate/archive).read_bytes())
put('manifest.json',(candidate/'manifest.json').read_bytes())
digest='41086375684e8d8b9d3f5bc9218db2ba66960dd8e512a4efc964e129162089d7'
assert sha((root/archive).read_bytes())==digest
with zipfile.ZipFile(root/archive) as z:z.extractall(root/'release')
for f in 'lab.py gallery.py extra.py harness.html folio.py probe.py verify.py reopen.py outcomes.py summary.py report.py report_check.py details.py review.py review.template.html report.template.html pilot.py dualtab.py conflict_review.py saved_check.py lag.py observe.py'.split():
 if (root/'freeze.json').exists() and (root/f).exists():continue
 s=(old/f).read_text(encoding='utf8')
 if f=='pilot.py':s=s.replace('2.13.8-review.zip','2.13.9-review.zip').replace(read(old/'manifest.json')['archive'],digest)
 if f in ('review.template.html','report.template.html','review.py','conflict_review.py'):
  for key in ['Round ','ROUND ','Instinct ','round','ux-instinct-','snapshot-','storage-']:s=s.replace(key+'51',key+'54')
  s=s.replace('of 12 planned','of 4 planned').replace('Both revisions start','The general version is reused from Round 51. Both revisions start')
 if f=='pack.py':s=s.replace("round_no='43'","round_no='49'").replace("count=8 if round_no=='40' else 12","count=4")
 if f=='report.template.html':s=s.replace('<a href="Insights.html">Extra checks and phone layouts</a>','').replace('desktop-only concurrency, resize and fullscreen checks','the desktop concurrency check')
 put(f,s.encode())
plan=[s for s in read(old/'plan.json') if s.startswith('folio ')]
put('plan.json',json.dumps(plan,indent=2).encode())
put('briefs.json',json.dumps({'folio':read(old/'briefs.json')['folio']},indent=2).encode())
(root/'pilot').mkdir(exist_ok=True)
for call in plan:
 app,model,arm,*r=call.split()
 if arm=='skill':continue
 stem=app+'-'+model.split('-')[-1]+('-r'+r[0] if r else '')+'-'+arm
 for suffix in ('.html','.json','390.png','1280.png'):
  name='pilot/'+stem+suffix
  if (old/name).exists():put(name,(old/name).read_bytes())
 for suffix in ['-actions.json','-layout.json','-lag.json']:
  name=stem+suffix
  if (old/name).exists():put(name,(old/name).read_bytes())
put('folio-ready',b'')
put('gallery-ready',b'')
files={k:sha((root/k).read_bytes()) for k in ('pilot.py','briefs.json','protocol.md','plan.json',archive,'manifest.json','folio.py','dualtab.py','outcomes.py')}
put('freeze.json',json.dumps(dict(files=files),indent=2).encode())
import pilot
for k,q in pilot.briefs.items():print(k,pilot.route.select(q)[0],len(pilot.route.select(q)[1]))
