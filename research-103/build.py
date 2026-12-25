import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-98').resolve()))
from common import *
import collections
stats=collections.Counter()
def trace(name):
 result={}
 for mode in ['other','owner']:
  r=read(Path('outputs',name+'.'+mode))
  assert r['valid'] and not r['errors']
  result[mode]=[r[k] for k in ('start','first','second','partial','continued','final')]
  stats[(name.split('-')[-1],mode)]+=r['correct']
 return result
controls="""<h3>Recorded two-finger test</h3>
<div class="row"><select id="order" aria-label="Which finger lifts first"><option value="other">Second finger lifts first</option><option value="owner">First finger lifts first</option></select>
<button id="backStep">Previous</button><button id="nextStep">Next step</button></div>
<p id="caption" aria-live="polite"></p><div id="plots" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;max-width:750px"></div>
<p>Blue drums · Red keyboard · Amber bass. Outlines mark starting positions. These are measurements from the original apps. The live demos below are independent.</p>"""
js="""let tick=0;
function drawTrace(){
 const own=$('order').value==='owner';
 const captions=['Starting positions','First finger moves the drums','Second finger drags over the keyboard',own?'First finger lifts':'Second finger lifts',own?'Second finger moves again. All instruments should stay still.':'First finger moves again. Only the drums should follow.','Both fingers are up'];
 $('caption').textContent=(tick+1)+' / 6 · '+captions[tick];
 $('backStep').disabled=tick===0;
 $('nextStep').textContent=tick===5?'Start over':'Next step';
 $('plots').replaceChildren();
 for(let i=0;i<2;i++){
  const data=records[index].traces[i===sides[index]?1:0][$('order').value];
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
$('nextStep').onclick=()=>{tick=(tick+1)%6;drawTrace()};
$('order').onchange=()=>{tick=0;drawTrace()};
"""
s=get(root/'compare.py').replace('98-','103-').replace('Round 98','Round 103').replace('round98-','round103-').replace('apps=apps,task=task','apps=apps,task=task,traces=[trace(name+"-"+arm) for arm in [base,new]]').replace("('Frozen','control','guided'),","")
s=s.replace(" Path(page+'.html')"," s=s.replace('</details>',controls+'</details>',1).replace('function load(){',js+'function load(){tick=0;drawTrace();',1)\n Path(page+'.html')")
exec(s)
print(stats)
