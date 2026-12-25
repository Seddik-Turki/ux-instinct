from pathlib import Path
import json,sys,zipfile,tempfile,subprocess,hashlib
p=Path('UX-Instinct-v2.18.33-preview.zip')
rows=json.loads(Path('regress.json').read_text())
out={'sha':hashlib.sha256(p.read_bytes()).hexdigest(),'total':len(rows),'changed':sum(r['changed'] for r in rows),'max':max(r['after'] for r in rows),'hooks':{}}
with tempfile.TemporaryDirectory() as tmp,zipfile.ZipFile(p) as z:
 z.extractall(tmp)
 for n in [488,504,509]:
  q=Path(f'../research-{n}/brief.txt').read_text(encoding='utf8').strip()
  values=[]
  for file in ['package/route.py','ux-instinct/scripts/route.py']:
   raw=subprocess.check_output([sys.executable,'-X','utf8',file,'hook-inline'],cwd=tmp,input=json.dumps({'prompt':q}),encoding='utf8')
   values.append(json.loads(raw)['hookSpecificOutput']['additionalContext'])
  assert values[0]==values[1] and len(values[0])<=1450
  required=['Show part with slider','unmodified wheel zoom','Keep focus','Arrow keys','BOTH texts','Send once'] if n==488 else ['caret and Send visible','Never revive A','keyboard activation separately']
  for phrase in required:assert phrase in values[0],phrase
  out['hooks'][n]=len(values[0])
print(out)
Path('receipts.json').write_text(json.dumps(out,indent=1))
