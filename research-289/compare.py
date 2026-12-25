from pathlib import Path
import sys,json,re,base64,hashlib
lab=Path.cwd()
src=lab.parent/'research-280'
sys.path.insert(0,str(src))
from preview import preview,render
from responsive import responsive
text=lambda f:f.read_text(encoding='utf8')
read=lambda f:json.loads(text(f))
rows=[]
for i in [1,2]:
 for model in ['astra','sol']:
  name=f'show{i}-{model}-nudge'
  apps=[];samples=[];tests=[]
  for n in [278,280]:
   f=lab.parent/f'research-{n}/outputs'/(name+'.html')
   d=read(f.with_suffix('.json'))
   assert d['model'].endswith(model) and d['output']==hashlib.sha256(f.read_bytes()).hexdigest()
   apps.append(preview(f) if n==280 else render(text(f)))
   samples.append({str(w):base64.b64encode(f.with_suffix(f'.{w}.jpg').read_bytes()).decode() for w in [320,390,600,768,1280]})
   pair={}
   for k in ['chat','note']:
    seed=read(lab/f'seeds-{n}'/(name+'.'+k+'.json'))
    assert seed['source']==d['output'] and seed['setup'] and not seed['errors'] and not seed.get('issue')
    assert all(len(x)==2 and all(isinstance(v,str) for v in x) for x in seed['pairs'])
    pair[k]=seed['pairs']
   tests.append(pair)
  rows.append(dict(id='turn289-'+name[:-6],label='Tideline · Drafts · '+str(len(rows)+1),apps=apps,samples=samples,tests=tests,model=d['model'],task='Open Try conflicting drafts. Look for Hazel 527 in the Salt Marsh conversation and visitor briefing. Compare how easily you can recover either version.'))
s=text(lab.parent/'research-58/review.template.html')
s=s.replace('58-v1','289-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 289 · Tideline').replace('round58.csv','round289.csv').replace('Skill on ','Later revision on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Two skill revisions from the previous Tideline rounds. Rate the design first. Practice edits stay in temporary storage. The examples start from real test captures of simulated data.</small>',s)
s=responsive(s)
s=s.replace('<button id="both">','<button id="openLab">Try conflicting drafts</button><button id="compareSize">Compare sizes</button><button id="both">',1).replace('<div id="panels">',text(lab/'lab.html')+text(src/'visual.html')+'<div id="panels">',1)
s=s.replace('function load(){',text(lab.parent/'research-284/toolbar.js')+'\n'+text(src/'visual.js')+'\n'+text(lab/'lab.js')+'\nfunction load(){',1)
(lab/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
