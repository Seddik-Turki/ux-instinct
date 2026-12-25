from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-442'))
from check import *
original=out/'show2-astra-control.html'
s=get(original)
assert matches(original)['valid']
a=s.index(' if(Math.abs(parseFloat(tags[0].style.left)')
b=s.index('\n}\nfunction render()',a)
fixed=(s[:a]+' placeLabels();'+s[b:]).replace('function draw(){',get(base/'labels.js')+'\nfunction draw(){').replace('</style>',get(base/'labels.css')+'\n</style>',1)
cases=['original','placed']
widths=[390,320,360,430,540,680,768,860,1024,1280,1440]
states=['start','orbit','zoom']
def capture(b,case):
 f=base/(case+'.html')
 raw=original.read_bytes() if case=='original' else fixed.encode()
 if not f.exists():f.write_bytes(raw)
 assert f.read_bytes()==raw
 f.with_suffix('.json').write_text(json.dumps(dict(output=sha(raw))))
 result={}
 for width in widths:
  with application(b,f,width) as (tab,errors):
   p=tab();p.wait_for_timeout(660)
   box=p.locator('#roof').bounding_box()
   for state in states:
    if state=='orbit':gesture(p,[box['x']+box['width']*.12,box['y']+box['height']*.61,round(box['width']*.24),-13])
    if state=='zoom':p.click('#zoomIn')
    p.wait_for_timeout(330)
    row=p.evaluate("""()=>{const tags=[...document.querySelectorAll('.panel-tag')];const others=[...document.querySelectorAll('.scene-heading,.expand,.hint,.view-controls')];let collisions=[];for(const [i,t] of tags.entries()){if(getComputedStyle(t).visibility==='hidden')continue;const a=t.getBoundingClientRect();for(const e of [...others,...tags.slice(i+1)]){if(!e.offsetWidth||getComputedStyle(e).visibility==='hidden')continue;const b=e.getBoundingClientRect();if(Math.min(a.right,b.right)>Math.max(a.left,b.left)&&Math.min(a.bottom,b.bottom)>Math.max(a.top,b.top))collisions.push([i,e.className])}}return {collisions,visible:tags.filter(t=>getComputedStyle(t).visibility!=='hidden').length,angles:tags.map(e=>e.innerText)}}""")
    key=str(width)+'.'+state
    row['text']=p.evaluate(get(root/'legibility.js'))['total']
    row['image']=sha(p.screenshot(path=base/(case+'.'+key+'.jpg'),quality=82))
    row['surface']=sha(p.locator('#roof').evaluate("e=>e.toDataURL()").encode())
    result[key]=row
   assert not errors,errors
  print(case,width,[result[str(width)+'.'+k]['collisions'] for k in states],flush=True)
 (base/(case+'.results.json')).write_text(json.dumps(result,indent=2))
if __name__=='__main__':
 with browser() as b:
  for case in sys.argv[1:] or cases:capture(b,case)
