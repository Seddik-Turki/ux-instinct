from pathlib import Path
import shutil,json,hashlib
root=Path(__file__).resolve().parent
prev=root.parent/'research-29'
out=root/'pilot'
out.mkdir(exist_ok=True)
def put(p,s):
 if p.exists():assert p.read_bytes()==s
 else:p.write_bytes(s)
def clone(f):put(root/f,(prev/f).read_bytes())
for f in ['briefs.json','gallery.py','lab.py','harness.html','real.py','extra.py','relay.py','relay_extra.py','folio.py','folio_overlap.py','history.py','validate.py']:
 clone(f)
for app in ['relay','folio']:
 for ext in ['json','html']:
  clone('pilot/'+app+'-astra-draft.'+ext)
s=(prev/'pilot.py').read_text(encoding='utf8').replace('2.10.6.zip','2.11.zip').replace('a967da78b49251d54289208aea0b4c24c049dc5cc4d15823aa0fc99091954d4e','9240b92afca086e6b8c9211a09258860fa47e81d459d468870fde0e647e57ef4')
s=s.replace(" if kinds-{'agent_message'", """ if 'error' in kinds:
  words=' '.join(str(e.get('message','')) for e in items if e['type']=='error').lower()
  print('Generation error', [k for k in ('usage limit','rate limit','quota','credit','timeout','disconnected','overloaded','unavailable','connection','network','stream') if k in words])
 if kinds-{'agent_message'""")
put(root/'pilot.py',s.encode())
files={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in ['briefs.json','pilot.py','UX-Instinct-v2.11.zip','manifest.json']}
put(root/'freeze.json',json.dumps(dict(files=files),indent=2).encode())
import pilot
for k in ['relay','folio']:
 print(k,pilot.route.select(pilot.briefs[k])[0],len(pilot.route.select(pilot.briefs[k])[1]))

