"""Screen-space measurements. Do not infer design preference from geometry."""
from kinetic import *
import csv
def measure(tab):
 p=tab()
 p.wait_for_timeout(450)
 return p.evaluate("""()=>{
 const canvas=document.querySelector('canvas'), rect=canvas.getBoundingClientRect();
 const pixels=canvas.getContext('2d').getImageData(0,0,canvas.width,canvas.height).data;
 const visible=e=>{if(!e)return null;const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&r.x<innerWidth&&r.right>0&&r.y<innerHeight&&r.bottom>0&&getComputedStyle(e).visibility==='visible'};
 const a=[];
 for(let y=0;y<canvas.height;y++)for(let x=0;x<canvas.width;x++){
  const i=(y*canvas.width+x)*4,r=pixels[i],g=pixels[i+1],b=pixels[i+2];
  if(pixels[i+3]>170&&r>1.7*g&&r>1.52*b&&r>65)a.push(x)
 }
 a.sort((x,y)=>x-y);
 const span=a.length?(a[Math.floor(.98*a.length)]-a[Math.floor(.02*a.length)]+1)*rect.width/canvas.width:null;
 return {stage_width:Math.round(rect.width),stage_height:Math.round(rect.height),red_span:span&&Math.round(span),red_area:Math.round(a.length*rect.width*rect.height/canvas.width/canvas.height),properties_visible:visible(document.querySelector('#dims,#diam')),selected_name_visible:visible(document.querySelector('#name')),fullscreen_visible:visible(document.querySelector('#full')),dpr:devicePixelRatio};
}""")
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for f in sorted(out.glob('kinetic-*.html')):
  if not f.with_suffix('.json').exists():continue
  dest=root/(f.stem+'-footprint.json')
  if not dest.exists() or 'null' in dest.read_text():
   result={}
   for w in (390,1280):
    with application(b,f,w) as (tab,errors):
     result[w]=measure(tab)
     assert not errors
   dest.write_text(json.dumps(result,indent=2))
  for w,row in json.loads(dest.read_text()).items():rows.append(dict(trial=f.stem,width=w,**row))
 b.close()
with (root/'footprint.csv').open('w',encoding='utf8',newline='') as f:
 writer=csv.DictWriter(f,fieldnames=list(rows[0]))
 writer.writeheader()
 writer.writerows(rows)
for r in rows:
 if r['width']=='390':print(r['trial'],r['red_span'],r['properties_visible'],r['selected_name_visible'])

