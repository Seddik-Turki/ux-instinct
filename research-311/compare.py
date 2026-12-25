from pathlib import Path
import sys,json,re
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-303'))
from preview import *
from responsive import responsive
rows=[]
for name,patch,model in [('show2-astra-nudge','repaired','GPT-6.3 Astra')]:
 original=out/(name+'.html')
 repaired=lab/(patch+'.html')
 meta=read(repaired.with_suffix('.json'))
 assert meta['original']==matches(original)['output'] and sha(repaired.read_bytes())==meta['output']
 a=preview(original)
 b=preview(repaired)
 for k,title in [('chat','Send a second message')]:
  r=read(root/'conflicts'/(name+'.'+k+'.json'))
  assert r['source']==meta['original'] and r['setup'] and all(r['stored'])
  task='Open Juniper. Choose Hazel 527 in the chat draft menu. Click Send. Immediately type Cotton 891 without clicking. Check the composer, then Send again. Compare the two transcripts. Can you still retrieve Birch 416 separately?'
  rows.append(dict(id='draft311-'+patch+'-'+k,label=model+' · '+title,apps=[a,b],states=[r['pairs'],r['pairs']],model=model+' · manual repair',task=task))

s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','311-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 311 · After Send').replace('round58.csv','round311.csv').replace('Skill on ','Local repair on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Same interface on both sides. One has a manual fix for what happens after Send. Reopen keeps local edits. Restart pair restores the original test. Choose Interaction to rate the behavior.</small>',s)
s=s.replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0])')
s=s.replace('Show task after voting on design','Try sending two messages').replace('function load(){',get(lab.parent/'research-284/toolbar.js')+'\nfunction load(){',1)
s=responsive(s)
(lab/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
