from pathlib import Path
import json,subprocess,sys,zipfile,hashlib
from holdout import examples
from cases import cases
src=Path('UX-Instinct-v2.17.13-candidate.zip')
with zipfile.ZipFile(src) as z:
 assert not z.testzip()
 for n in ['route.py','library.json']:
  assert z.read('package/'+n)==z.read('ux-instinct/scripts/'+n)==Path('release/package',n).read_bytes()
def hint(q,sub):
 cp=subprocess.run([sys.executable,'-X','utf8','release/'+sub+'/route.py','hook-inline'],input=json.dumps(dict(prompt=q)),encoding='utf8',capture_output=True,check=True)
 return json.loads(cp.stdout or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
for q,want in [cases[0],cases[-1],(examples['treatment'][1],True),(examples['releases'][1],False),(Path('brief.txt').read_text().strip(),True)]:
 a,b=[hint(q,sub) for sub in ['package','ux-instinct/scripts']]
 assert a==b and ('Archive current notes' in a)==want
 if q.startswith('Build Cuehouse'):assert a==Path('proposed.txt').read_text().strip()
 print(len(a),want)
for f in ['before','after','original-validation','new-validation','regression']:
 d=json.loads(Path(f+'.json').read_text())
 print(f,len(d),sum(x['expected']==x['actual'] for x in d))
