from variants import *
import base64
rows=[]
for i,name in enumerate(names):
 src=out/(name+'.html')
 fixed=lab/'paragraphs'/src.name
 assert sha(fixed.read_bytes())==read(fixed.with_suffix('.json'))['output']
 assert matches(src)['output']==read(fixed.with_suffix('.json'))['source']
 shots=[]
 for d,f in [(lab.parent/'research-237/232',src),(lab/'paragraphChecks',fixed)]:
  obs=read(d/(name+'.json'))
  assert obs['source']==sha(f.read_bytes()) and obs['pass'] and not obs['errors']
  shots.append(['data:image/png;base64,'+base64.b64encode((d/(name+'.'+k+'.png')).read_bytes()).decode() for k in ['draft','sent']])
 rows.append(dict(id='direction'+str(i),label='Two languages · '+str(i+1),model='Local direction experiment',task='Inspect each line in the composer and after sending. Check the number 42, the question mark and the English full stop. Use Solo to try typing.',apps=[preview(src),preview(fixed)],shots=shots))
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','238-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 238 · Mixed-language messages').replace('round58.csv','round238.csv').replace('Skill on ','Local change on ').replace('trial,model,skill','trial,model,adjustment')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Each pair uses one generated app and a local text direction change. The recorded messages are synthetic. These votes are separate from model scores.</small>',s)
s=s.replace('Show task after voting on design','Inspect recorded messages and try the sample').replace('</details>',get(lab/'view.html')+'</details>',1)
s=s.replace('function load(){',get(lab/'view.js')+'\nfunction load(){renderShots();')
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
