from pathlib import Path
import sys
lab=Path.cwd()
src=lab.parent/'research-284'
sys.path.insert(0,str(src))
from common import *
rows=[]
for i,f in enumerate(sorted(lab.glob('show*-astra-control.html'))):
 raw=out/f.name
 m=read(f.with_suffix('.meta'))
 assert matches(raw)['output']==m['source'] and m['patch']==sha(f.read_bytes())
 assert get(raw).split('</style>')[1]==get(f).split('</style>')[1]
 rows.append(dict(id='reach305-'+str(i),label='Daybreak · Pair '+str(i+1),model='GPT-6.3 Astra · CSS repair',apps=[render(get(raw)),render(get(f))],task='Find the blue pedestal. Click its middle, then press Right. Check that only Cobalt moved. Change the window size and try another camera angle.'))
assert len(rows)==2
s=get(src.parent/'research-58/review.template.html')
s=s.replace('58-v1','305-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 305 · Landscape').replace('round58.csv','round305.csv').replace('Skill on ','CSS change on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Each pair uses the same app. One side has a manual layout adjustment for short landscape windows. The previews scale to fit. Switch to A or B for a larger view.</small>',s)
s=s.replace('<button id="both">','<select id="size" aria-label="Live window size"><option>568 × 320</option><option>667 × 375</option><option>720 × 360</option></select><button id="both">',1)
s=s.replace('</style>','#panels .device{position:relative;overflow:hidden;max-width:100%;margin:auto;border-radius:8px;background:white}#panels iframe{position:absolute;inset:0;transform-origin:top left;min-height:0}@media(max-width:1160px){#panels:not(.single){display:block}section{margin-bottom:18px}}</style>',1)
s=s.replace('s.append(f);',"""const box=document.createElement('div');box.className='device';box.append(f);s.append(box);watchSize.observe(s);""").replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected')
s=s.replace('function load(){',get(src/'toolbar.js')+"""
function fitFrame(section){
 const [w,h]=$('size').value.split(' × ').map(Number), f=section.querySelector('iframe');
 const scale=Math.min(1,section.clientWidth/w);
 Object.assign(f.parentElement.style,{width:w*scale+'px',height:h*scale+'px'});
 Object.assign(f.style,{width:w+'px',height:h+'px',transform:'scale('+scale+')'});
}
const watchSize=new ResizeObserver(es=>es.forEach(e=>{if(e.target.isConnected)fitFrame(e.target)}));
$('size').onchange=()=>[...$('panels').children].forEach(fitFrame);
function load(){watchSize.disconnect();""",1)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
