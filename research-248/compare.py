from pathlib import Path
import sys,re,base64,json
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-244'))
from preview import *
src=out/'show1-sol-nudge.html'
dest=lab/'stack.html'
assert matches(src)['output']==read(dest.with_suffix('.json'))['source']
assert sha(dest.read_bytes())==read(dest.with_suffix('.json'))['output']
shots=[]
for variant in ['original','stack']:
 shots.append({p.stem[len(variant)+1:]:'data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode() for p in lab.glob(variant+'-*.png')})
assert len(shots[0])==len(shots[1])==10
rows=[dict(id='episode-tabs',label='Nightjar · Episode switcher',model='Local layout experiment',task='Compare the episode titles and artwork in each capture. Switch widths and languages. In the live panels, try each episode.',apps=[preview(src),preview(dest)],shots=shots)]
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','248-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 248 · Episode switcher').replace('round58.csv','round248.csv').replace('Skill on ','Adjustment on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>One generated app with a local layout adjustment. These votes are separate from the main benchmark.</small>',s)
ui="""<section style="max-width:900px;padding-block:14px"><strong>Phone captures</strong>
<select aria-label="Phone width" id="phoneW"><option>381</option><option>320</option><option>390</option><option>470</option><option>471</option></select> px
<select aria-label="Language for captures" id="phoneL"><option value="english">English</option><option value="arabic">العربية</option></select>
<div style="display:flex;flex-wrap:wrap;align-items:start;gap:8px" id="captures"></div></section>"""
js="""function renderShots(){
 const key=$('phoneL').value+'-'+$('phoneW').value;
 $('captures').replaceChildren();
 for(let i=0;i<2;i++){
  const box=document.createElement('figure'),title=document.createElement('figcaption'),img=new Image();
  box.style.cssText='margin:0;max-width:100%;padding-top:8px';img.style.cssText='max-width:100%;height:auto;display:block;border-radius:6px';
  title.textContent='Side '+labels[i];img.alt=title.textContent+' at '+key;
  img.src=records[index].shots[Number(i===sides[index])][key];
  box.append(title,img);$('captures').append(box)
 }
}
$('phoneW').onchange=renderShots;$('phoneL').onchange=renderShots;
"""
s=s.replace('</details>',ui+'</details>',1).replace('function load(){',js+'function load(){renderShots();')
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
