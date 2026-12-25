import json,hashlib,re,sys,subprocess
from pathlib import Path
root=Path.cwd()
sys.path[:0]=['release/package','../research-63']
from buildreview import render
import route
get=lambda p:p.read_text(encoding='utf8')
sha=lambda b:hashlib.sha256(b).hexdigest()
records=[]
for i,k,a,title,task in [
 (83,'folio','inline','Quire','Write a paragraph, make another edit and undo it. Reopen the app and check your draft. If you use an input method editor, try reopening during an unconfirmed composition.'),
 (84,'radio','patched','Signal Room','Leave different drafts in two rooms. Switch between rooms, reopen and check both drafts. Send one and start a new message while it is pending.'),
 (85,'stall','inline','Arcade','Use Solo. Move the red counter, release and undo. Start another move and press Escape during the drag. Release and redo. Orbit and reset the camera. Check the counter position.')]:
 p=Path(f'../research-{i}')
 q=get(p/'brief.txt').strip()
 hint=get(p/'context.txt').strip()
 assert route.guidance(q,True)==hint
 assert route.prepare(q,True)==q+'\n\n'+hint
 for loc in ['package','ux-instinct/scripts']:
  for mode in ['inline','hook-inline']:
   output=subprocess.check_output([sys.executable,'-X','utf8',f'release/{loc}/route.py',mode],input=q if mode=='inline' else json.dumps(dict(prompt=q)),encoding='utf8').strip()
   assert (output if mode=='inline' else json.loads(output)['hookSpecificOutput']['additionalContext'])==hint
 print(k,len(hint))
 for j,m in enumerate(['astra','sol']):
  apps=[]
  for arm in ['control',a]:
   f=Path(f'../research-{82 if i==83 and arm=="control" else i}/outputs/{k}-{m}-{arm}.html')
   meta=json.loads(get(f.with_suffix('.json')))
   assert sha(f.read_bytes())==meta['output'] and sha(q.encode())==meta['prompt']
   assert meta['hint']==hint if arm==a else not meta.get('hint')
   apps.append(render(get(f)))
  records.append(dict(id=k+'-'+m,model=meta['model'],label=title+' · '+str(j+1),apps=apps,task=task))
s=get(Path('../research-58/review.template.html'))
s=s.replace('58-v1','86-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 86').replace('round58.csv','round86.csv').replace('Skill on ','Inline on ').replace('trial,model,skill','trial,model,inline')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Six pairs from earlier studies. Same brief per pair. One side received short guidance. Vote on design first, then open the task. Use Solo for more space.</small>',s)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
q=get(Path('../research-85/qa.py')).replace('from gestures import *','from pathlib import Path\nroot=Path.cwd()\nimport sys\nfrom playwright.sync_api import sync_playwright')
q=q[:q.index('   c=canvas(f)')]+"""   f.locator('body').evaluate('e=>e.dataset.old=1')
   p.click('[data-reopen="'+side+'"]')
   f.locator('body:not([data-old]) button').first.wait_for(state='attached')
"""+q[q.index("  p.click('#behavior"):]
Path('qa.py').write_text(q.replace('Candidate on','Inline on').replace("'Review.html',2","'Review.html',6"),encoding='utf8')


