import sys,json,hashlib,subprocess
from pathlib import Path
sys.path.insert(0,str(Path('../research-513').resolve()))
from cases_loader import load
A=load(Path('../research-529/release/package/route.py'))
B=load(Path('release/package/route.py'))
results={}
def verify(k,q,actual):
 old,new=[m.guidance(q,True) or '' for m in [A,B]]
 assert A.guidance(q,False)==B.guidance(q,False)
 assert bool(old)==bool(new) and len(new)<=1450
 if old!=new:
  assert '4.5:1' in new or '4.5:1' not in old
  assert 'Reserve composer row' in new and 'Keep drafts per room' in old
  for token in ['Keep later edits','Keep focus','Honor multiline/IME','Keep drafts per room','Arrow keys nudge','Restore text editions','immediate Ctrl+Shift+Z','Bind Send click','Reopen both','Local Undo only','Tab at 680x360','Scroll draft to end only if already there','Reserve control space','Never revive A.','Undo local typing']:
   if token in old:assert token in new,(k,token)
 if actual:
  for p in ('package','ux-instinct/scripts'):
   output=subprocess.check_output([sys.executable,'release/'+p+'/route.py','hook-inline'],input=json.dumps({'prompt':q}),encoding='utf8')
   assert json.loads(output)['hookSpecificOutput']['additionalContext']==new
  print(k,len(old),len(new),new[-66:])
  assert '4.5:1' in new or '4.5:1' not in old,k
  Path(k+'.txt').write_text(new)
 results[k]=[len(old),len(new),old!=new,new.startswith(old)]
for f in sorted(Path('..').glob('research-*/brief.txt')):
 k=f.parent.name[9:]
 if not k.isdigit() or int(k)>516:continue
 q=f.read_text(encoding='utf8').strip()
 real=k in ['509','515','516']
 if real:assert set(json.loads((f.parent/'freeze.json').read_text())['prompts'].values())=={hashlib.sha256(q.encode()).hexdigest()}
 verify(k,q,real)
for k in ['wardrobe','screen']:verify(k,Path('../research-530/'+k+'.txt').read_text(encoding='utf8').strip(),True)
print(len(results),sum(v[2] for v in results.values()),sum(not v[3] for v in results.values()),max(v[1] for v in results.values()))
Path('delta.json').write_text(json.dumps(results,indent=1))

