from pathlib import Path
import sys,json,hashlib
root=Path(__file__).resolve().parent
src=root.parent/'research-58'
sys.path.insert(0,str(src))
from gallery import wrap
from verify61 import test,sync_playwright
block=(src/'review.py').read_text(encoding='utf8')
block=block[block.index(' return wrap(code)'):block.index('def build():')]
ns={'wrap':wrap}
exec('def shim(code):\n'+block,ns)
records=[]
for model in ['sol','astra']:
 for kind in ['resume']:
  apps=[]
  for arm in ['project',kind]:
   f=root/'host'/(arm+'-'+model+'.html')
   if not f.exists():break
   meta=json.loads(f.with_suffix('.json').read_text())
   assert meta['output']==hashlib.sha256(f.read_bytes()).hexdigest()
   apps.append(ns['shim'](f.read_text(encoding='utf8')).replace('snapshot-58','snapshot-61').replace('storage-58','storage-61'))
  if len(apps)!=2:continue
  records.append(dict(id=kind+'-'+model+'-r1',model=meta['model']+' · '+kind,label='Workshop · '+str(1+len(records)),task='In the second field type Red triangles. Move the caret to just before triangles. Wait two seconds and use Reopen. Try Continue if available, otherwise use Tab to reach the second field. Type and blue with a trailing space. Where did the words land?',apps=apps))
s=(src/'review.template.html').read_text(encoding='utf8')
s=s.replace('Round 58','Round 61').replace('instinct-58','instinct-61-caret').replace('round58.csv','round61-caret.csv').replace('snapshot-58','snapshot-61').replace('storage-58','storage-61')
s=s.replace('Skill on ','Setup on ').replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks.', 'Both revisions start from the same workshop form. One guide adds advice on returning to a field. Reopen captures local storage and starts a fresh tab.')
assert records
dest=root/'Resume.html'
dest.write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  print(w,len(test(b,w,dest.as_uri())))
 b.close()

