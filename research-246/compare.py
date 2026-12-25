from pathlib import Path
import sys,re,json,csv,math
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-218'))
from common import *
variants=[out/'show1-astra-nudge.html',lab/'adapted.html']
cases=[(1040,'tiny'),(1040,'still'),(1040,'cancel'),(1280,'tiny'),(1450,'tiny'),(960,'tiny')]
base=['start','preview','resized','tiny','release']
rows=[];apps=[];traces=[];cues={}
for f in variants:
 assert sha(f.read_bytes())==read(lab/'hashes.json')[f.name]
 apps.append(render(get(f)))
 trace={}
 for width,action in cases:
  tag=str(width)+action
  keys=base+([] if action=='cancel' else ['undo','redo'])
  r=read(lab/f'{width}-{action}-{f.stem}.json')
  assert r['source']==sha(f.read_bytes()) and not r['errors']
  trace[tag]=[r[k] for k in keys]
  cues[tag]=['Start at 1280 pixels wide.','Drag the blue capsule. Hold the pointer down.',f'Change the viewport width to {width} pixels.' if width!=1280 else 'Wait at the original width.','Keep the pointer still.' if action=='still' else 'Move just two pixels to the right.','Press Escape and release.' if action=='cancel' else 'Release the pointer.']+([] if action=='cancel' else ['Undo','Redo'])
  rows.append(dict(variant='original' if f==variants[0] else 'adjusted',width=width,action=action,shift=round(math.dist(r['preview'][1],r['release'][1]),3),beforeRelease=r['delta'],history=int(r['history']),passed=int(r['pass'])))
 traces.append(trace)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
record=dict(id='anchor01',model='Local drag experiment',label='Orbit Hall · Holding a drag',task='Try dragging the blue capsule. In the recording, compare the position before and after release. Which side preserves your intended placement?',apps=apps,trace=traces)
s=get(lab.parent/'research-58/review.template.html')
s=s.replace('58-v1','246-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 246 · Holding a drag').replace('round58.csv','round246.csv').replace('Skill on ','Adjustment on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Same app, one local behavior change. Try the recordings for a reproducible resize. The gold cells show changed coordinates.</small>',s)
ui=get(lab.parent/'research-235/replay.html')
options=''.join(f'<option value="{width}{mode}">{width} px · '+dict(still='release without moving',tiny='two pixels',cancel='Escape')[mode]+'</option>' for width,mode in cases)
ui=re.sub('<option.*?</select>',options+'</select>',ui)
ui=ui.replace('</table>','</table><p id="distance"></p>')
js='const cues='+json.dumps(cues)+';\nlet step=0;\n'+get(lab.parent/'research-235/replay.js').split('let step=0;')[1]
js=js.replace(" $('steps').replaceChildren();",""" $('steps').replaceChildren();
 $('distance').textContent=step<2?'Compare the blue capsule’s position after the drag.':labels.map((label,i)=>{
 const values=rec.trace[Number(i===sides[index])][mode],a=values[1][1],b=values[step][1];
 return label+' moved '+Math.hypot(a[0]-b[0],a[1]-b[1]).toFixed(2)+' m from the preview';
 }).join(' · ');""")
s=s.replace('</details>',ui+'</details>',1).replace('function load(){',js+'\nfunction load(){drawSteps();')
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps([record]).replace('<',r'\u003c')),encoding='utf8')
