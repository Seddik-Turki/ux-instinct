from pathlib import Path
import json,hashlib,zipfile
root=Path(__file__).resolve().parent
old=root.parent/'research-38'
cand=root.parent/'research-39'
def put(n,data):
 p=root/n
 if p.exists():assert p.read_bytes()==data,n
 else:p.write_bytes(data)
def read(f):return json.loads(f.read_text(encoding='utf8'))
sha=lambda b:hashlib.sha256(b).hexdigest()
archive='UX-Instinct-v2.13.0.zip'
for f in (archive,'manifest.json'):put(f,(cand/f).read_bytes())
digest='32d5bdc32df0fc14e02a0309b2d159fb15ac3db4bc0fb17281a1c0d78eaa7518'
assert sha((root/archive).read_bytes())==digest
with zipfile.ZipFile(root/archive) as z:z.extractall(root/'release')
for f in 'lab.py gallery.py extra.py real.py harness.html batch.py beacon.py margin.py probe.py keys.py reconnect.py verify.py reopen.py outcomes.py report.py report_check.py supplement.py review.py review.template.html report.template.html pilot.py'.split():
 s=(old/f).read_text(encoding='utf8')
 if f=='pilot.py':s=s.replace('2.12.2','2.13.0').replace(read(old/'manifest.json')['archive'],digest)
 if f in ('review.template.html','report.template.html'):
  s=s.replace('Instinct 38','Instinct 40').replace('Round 38','Round 40').replace('ROUND 38','ROUND 40').replace('round38','round40').replace('ux-instinct-38','ux-instinct-40').replace('of 12 planned','of 8 planned').replace('Both revisions start','The control is reused from Round 38. Both revisions start')
 if f=='review.py':s=s.replace('Take Beacon offline.', 'Type two lines with Enter. Try Ctrl or Cmd plus Enter. Take Beacon offline.')
 put(f,s.encode())
for f in ['parallel_edits.py','close_tabs.py']:
 put(f,(cand/f).read_text(encoding='utf8').replace("here.parent/'research-38'","here").encode())
plan=[s for s in read(old/'plan.json') if not s.startswith('prism')]
put('plan.json',json.dumps(plan,indent=2).encode())
put('briefs.json',json.dumps({k:v for k,v in read(old/'briefs.json').items() if k!='prism'},indent=2).encode())
(root/'pilot').mkdir(exist_ok=True)
for call in plan:
 app,model,arm,*r=call.split()
 if arm=='skill':continue
 stem=app+'-'+model.split('-')[-1]+('-r'+r[0] if r else '')+'-'+arm
 for suffix in ('.html','.json','390.png','1280.png'):
  name='pilot/'+stem+suffix
  if (old/name).exists():put(name,(old/name).read_bytes())
 for suffix in ['-actions.json','-keys.json','-layout.json','-cold.json']:
  name=stem+suffix
  if (old/name).exists():put(name,(old/name).read_bytes())
for app in ('beacon','margin'):
 name=app+'-results.json'
 put(name,json.dumps({k:v for k,v in read(old/name).items() if '-skill' not in k},indent=2).encode())
files={k:sha((root/k).read_bytes()) for k in ('pilot.py','briefs.json','protocol.md','plan.json',archive,'manifest.json','close_tabs.py','parallel_edits.py','keys.py','outcomes.py','beacon.py','margin.py')}
put('freeze.json',json.dumps(dict(files=files),indent=2).encode())
import pilot
for k,q in pilot.briefs.items():print(k,pilot.route.select(q)[0],len(pilot.route.select(q)[1]))
