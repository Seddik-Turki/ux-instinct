from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-355').resolve()))
exec(Path('../research-355/place.py').read_text(encoding='utf8').split('with sync_playwright()')[0])
n='show2-astra-nudge'
f=out/(n+'.html')
md=matches(f)
out=Path.cwd()
src=get(f)
anchor='    const previous=scroller.scrollTop;'
assert src.count(anchor)==1
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for tag,fix in [('raw',anchor),('guard','    if(!scroller.clientHeight)return;'+chr(10)+anchor),('retain',"""    if(!scroller.clientHeight)return;
    if(!scroller.dataset.listen){
     scroller.dataset.listen="true";
     scroller.addEventListener("scroll",()=>{
      if(scroller.clientHeight)scroller.dataset.offset=String(scroller.scrollTop)
     });
    }
    const previous=scroller.scrollTop||Number(scroller.dataset.offset)||0;""")]:
  target=out/(tag+'.html')
  target.write_bytes(src.replace(anchor,fix).encode())
  trace=target.with_suffix('.json')
  r=dict(source=md['output'],output=sha(target.read_bytes()),diagnostic=True)
  trace.write_text(json.dumps(r))
  with application(b,target,1280) as (tab,errors):
   r['errors']=errors
   trial(tab,n,r)
   trace.write_text(json.dumps(r,indent=2))
   print(tag,r['selection'],[r[k]['scroll'] for k in ['lineBefore','lineReturn','lineFocus']],errors,flush=True)
   for k in ['lineBefore','lineReturn','lineFocus']:
    (out/(n+'.'+k+'.jpg')).replace(out/(tag+'.'+k+'.jpg'))
 b.close()
