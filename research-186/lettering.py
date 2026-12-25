from common import *
from PIL import Image,ImageChops
import io
measure="""words=>{
 let walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT), ranges=words.map(()=>[]);
 for(let n;n=walker.nextNode();){
  const j=words.indexOf(n.textContent.trim());if(j<0)continue
  if(n.parentElement.closest('style,script,svg'))continue;
  const r=new Range();r.selectNodeContents(n);let b=r.getBoundingClientRect();
  if(b.width>1&&b.height>1&&b.top<innerHeight&&b.bottom>0)ranges[j].push(r)
 }
 const style=document.createElement('style');document.head.append(style);
 CSS.highlights.clear()
 ranges.forEach((rs,j)=>CSS.highlights.set('check'+j,new Highlight(...rs)))
 window.paintTest=(j,color)=>{style.textContent=words.map((_,i)=>'::highlight(check'+i+'){color:'+(i===j?color:'transparent')+'}').join('\\n')};
 return ranges.map(rs=>rs.length)
}"""
def pair(p,words):
 counts=p.evaluate(measure,words)
 def snap(i,color):
  p.evaluate('([i,c])=>paintTest(i,c)',[i,color])
  return Image.open(io.BytesIO(p.screenshot(animations='disabled'))).convert('RGB')
 masks=[]
 for i in [0,1]:
  diff=ImageChops.difference(snap(i,'black'),snap(i,'white')).convert('L')
  masks.append(diff.point(lambda v:255 if v>55 else 0))
 hits=ImageChops.multiply(*masks)
 return dict(words=words,counts=counts,pixels=[m.histogram()[255] for m in masks],intersection=hits.histogram()[255],bounds=hits.getbbox())
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for path in sorted(out.glob('*.layout')):
  dest=path.with_suffix('.lettering')
  if dest.exists():continue
  rows={}
  for w,d in read(path).items():
   if not d['hits']:continue
   with application(b,path.with_suffix('.html'),int(w)) as (tab,errors):
    p=tab()
    p.wait_for_timeout(800)
    rows[w]=dict(errors=errors,checks=[pair(p,list(z)) for z in sorted(set(tuple(x) for x in d['hits'])) if z[0]!=z[1]])
    print(path.stem,w,[(r['words'],r['pixels'],r['intersection']) for r in rows[w]['checks']],flush=True)
  dest.write_text(json.dumps(rows))
 b.close()
