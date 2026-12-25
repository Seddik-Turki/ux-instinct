from pathlib import Path
import sys,json,re
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-297'))
from preview import *
from responsive import responsive
rows=[]
for name,patch,model in [('show1-astra-nudge','repaired','GPT-6.3 Astra'),('show2-sol-nudge','sol-repaired','GPT-6.2 Sol')]:
 original=out/(name+'.html')
 repaired=lab/(patch+'.html')
 meta=read(repaired.with_suffix('.json'))
 assert meta['original']==matches(original)['output'] and sha(repaired.read_bytes())==meta['output']
 a=preview(original)
 b=preview(repaired)
 for k,title in [('note','Back cover'),('chat','Message')]:
  r=read(root/'conflicts'/(name+'.'+k+'.json'))
  assert r['source']==meta['original'] and r['setup'] and all(r['stored'])
  task='Open The Blue Gate. '+('Find Hazel 527 in the back cover drafts. Save the older version without typing, then choose Reopen above the app. Which text came back?' if k=='note' else 'Find the message draft starting with Hazel 527. Send and reopen the app. Check the conversation for exactly one copy.')
  rows.append(dict(id='draft300-'+patch+'-'+k,label=model+' · '+title,apps=[a,b],states=[r['pairs'],r['pairs']],model=model+' · manual repair',task=task))

s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','300-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 300 · Recover a draft').replace('round58.csv','round300.csv').replace('Skill on ','Local repair on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Same interface on both sides. One has a manual save fix. Hover over a draft number or focus it to check its label. Reopen keeps local edits. Restart pair restores the original test. Choose Interaction to rate the behavior.</small>',s)
s=s.replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0])')
s=s.replace('Show task after voting on design','Try recovering Hazel 527').replace('function load(){',get(lab.parent/'research-284/toolbar.js')+'\nfunction load(){',1)
s=responsive(s)
(lab/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
