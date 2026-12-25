import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-98').resolve()))
from common import *
import collections
stats=collections.Counter()
from functools import lru_cache
@lru_cache(None)
def trace(name):
 result={}
 for mode in ['capture']:
  r=read(Path('outputs',name+'.'+mode))
  assert r['valid'] and not r['errors']
  result[mode]=[r[k] for k in ('initial','preview','afterLoss','released')]
  stats[(name.split('-')[-1],mode)]+=r['rollback']
 return result
controls="""<h3>Recorded drag interruption</h3>
<div class="row">
<button id="backStep">Previous</button><button id="nextStep">Next step</button></div>
<p id="caption" aria-live="polite"></p><div id="plots" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;max-width:750px"></div>
<p>Blue drums · Red keyboard · Amber bass. Outlines mark starting positions. These are measurements from the original apps. The live demos below are independent.</p>"""
js="""let tick=0;
function drawTrace(){
 const captions=['Starting positions','The drums move while the pointer is down','The stage loses pointer capture. The drums should return to the outline.','Pointer released. The interrupted move should stay cancelled.'];
 $('caption').textContent=(tick+1)+' / 4 · '+captions[tick];
 $('backStep').disabled=tick===0;
 $('nextStep').textContent=tick===3?'Start over':'Next step';
 $('plots').replaceChildren();
 for(let i=0;i<2;i++){
  const data=records[index].traces[i===sides[index]?1:0].capture;
  const centered=data[0].some(row=>row.some(x=>x<0));
  const dot=([x,z],j,old)=>'<circle cx="'+(x+(centered?5:0))+'" cy="'+(z+(centered?3:0))+'" r=".23" fill="'+(old?'none':['#c54b38','#2566cb','#d69220'][j])+'" stroke="'+(old?'#80837b':'white')+'" stroke-width=".045"/>';
  let block=document.createElement('div');
  block.innerHTML='<b>'+labels[i]+'</b><svg style="display:block;width:100%;background:#eeeae0;border-radius:8px;margin:6px 0" viewBox="-.35 -.35 10.7 6.7" aria-hidden="true">'+data[0].map((p,j)=>dot(p,j,true)).join('')+data[tick].map((p,j)=>dot(p,j,false)).join('')+'</svg>';
  let text=document.createElement('div');
  text.style.fontSize='13px';text.textContent='Drums (X, Z) '+data[tick][1].join(', ')+' m';
  block.append(text);$('plots').append(block)
 }
}
$('backStep').onclick=()=>{tick=Math.max(0,tick-1);drawTrace()};
$('nextStep').onclick=()=>{tick=(tick+1)%4;drawTrace()};

"""
s=get(root/'compare.py').replace('98-','109-').replace('Round 98','Round 109').replace('round98-','round109-').replace('apps=apps,task=task','apps=apps,task=task,traces=[trace(name+"-"+arm) for arm in [base,new]]').replace("('Frozen','control','guided'),","")
s=s.replace(" Path(page+'.html')"," s=s.replace('</details>',controls+'</details>',1).replace('function load(){',js+'function load(){tick=0;drawTrace();',1)\n Path(page+'.html')")
s=s.replace('Drag the blue drum kit and release.', 'Choose Release capture and drag the blue drum kit. Once capture is lost, check that the drums return to their starting point. Then drag again normally and release.')
exec(s)
print(stats)

