from pathlib import Path
import sys,json,re
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-280'))
from preview import *
from responsive import responsive
name='show2-astra-nudge'
original=out/(name+'.html')
patch=lab/'preserve.html'
meta=read(lab/'preserve.json')
assert meta['original']==matches(original)['output'] and sha(patch.read_bytes())==meta['output']
a=preview(original)
b=a
changes=[("if(!write(!chat))return;","if(!write(false))return;"),("status.textContent='Briefing saved';","if(rev)storage.setItem(base+'Selected',rev);status.textContent='Briefing saved';"),("load(db.heads().find(x=>!x.sent)||db.heads()[0]);","const active=db.heads(), selected=!chat&&storage.getItem(base+'Selected'); load(active.find(x=>!x.sent&&x.id===selected)||active.find(x=>!x.sent)||active[0]);")]
raw=get(original)
for old,new in changes:
 assert b.count(old)==1
 b=b.replace(old,new)
 raw=raw.replace(old,new)
assert raw==get(patch)
rows=[]
for k,title in [('note','Visitor briefing'),('chat','Private message')]:
 states=[]
 for p,digest in [(lab.parent/'research-289/seeds-280'/(name+'.'+k+'.json'),meta['original']),(lab/'practice'/(k+'.json'),meta['output'])]:
  r=read(p)
  assert r['source']==digest and r['setup'] and all(r['stored'])
  states.append(r['pairs'])
 task='Open Salt Marsh. '+('Select Visitor briefing, find the version starting with Hazel 527 and save it. Reopen the app, return to the briefing and check which text is active.' if k=='note' else 'Find the draft starting with Hazel 527. Send it and reopen the app. Check the conversation for exactly one copy.')
 rows.append(dict(id='draft290-'+k,label=title,apps=[a,b],states=states,model='GPT-6.3 Astra · manual repair',task=task))
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','290-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 290 · Recover a draft').replace('round58.csv','round290.csv').replace('Skill on ','Local repair on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Same interface on both sides. One has a manual change to how drafts are saved. Reopen keeps local edits. Restart pair restores the original test. Choose Interaction to rate the behavior.</small>',s)
s=s.replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0])')
s=s.replace('Show task after voting on design','Try recovering Hazel 527').replace('function load(){',get(lab.parent/'research-284/toolbar.js')+'\nfunction load(){',1)
s=responsive(s)
(lab/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
