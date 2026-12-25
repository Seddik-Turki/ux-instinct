from pathlib import Path
import sys,json,io
from PIL import Image,ImageChops
sys.path.insert(0,str(Path('../research-173').resolve()))
from common import *
exec(get(root/'layout.py').split('with sync_playwright()')[0])
check=check.replace('const boxes=[]','window.nodes176=[];const boxes=[]').replace('hits.push([z.t.textContent.trim().slice(0,30),t.textContent.trim().slice(0,30)])','hits.push([nodes176.push(z.t)-1,nodes176.push(t)-1])')
def measure(p):
 p.add_style_tag(content="""*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}::highlight(probeWhite){color:white}::highlight(probeBlack){color:black}::highlight(probeHide){color:transparent}""")
 p.wait_for_timeout(200)
 pairs=p.evaluate(check)['hits']
 def mask(i,j):
  states=[]
  for color in ['Black','White','Black']:
   p.evaluate("""([i,j,c])=>{
    for(let k of ['Black','White','Hide'])CSS.highlights.delete('probe'+k)
    for(let [n,s] of [[i,c],[j,'Hide']]){
     let r=new Range();r.selectNodeContents(nodes176[n]);CSS.highlights.set('probe'+s,new Highlight(r))
    }
   }""",[i,j,color])
   states.append(Image.open(io.BytesIO(p.screenshot())).convert('RGB'))
  if ImageChops.difference(states[0],states[2]).getbbox():return None
  return ImageChops.difference(*states[:2]).convert('L').point(lambda x:255 if x>47 else 0)
 results=[]
 for i,j in pairs:
  words=p.evaluate('([i,j])=>[i,j].map(n=>nodes176[n].textContent.trim().slice(0,32))',[i,j])
  m=mask(i,j);n=mask(j,i)
  if m is None or n is None or not m.getbbox() or not n.getbbox():
   results.append([words,None]);continue
  results.append([words,ImageChops.multiply(m,n).histogram()[-1]])
 return results
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 page=b.new_page()
 for distance,expected in [(0,True),(44,False)]:
  page.set_content(f'<div style="position:absolute;top:5px;font:60px Arial">Hello</div><div style="position:absolute;top:{5+distance}px;font:60px Arial">Hello</div>')
  x=measure(page)
  print('calibrate',distance,x,flush=True)
  assert x and x[0][1]!=None and (x[0][1]>0)==expected
 page.close()
 for study in sys.argv[1:]:
  for f in (root.parent/('research-'+study)/'outputs').glob('*.layout'):
   for w,t in read(f).items():
    if not t['hits']:continue
    dest=Path(study+'-'+f.stem+'-'+w+'.json')
    if dest.exists():continue
    app=f.with_suffix('.html')
    assert sha(app.read_bytes())==read(f.with_suffix('.json'))['output']
    with application(b,app,int(w)) as (tab,errors):
     p=tab()
     p.wait_for_timeout(650)
     result=measure(p)
     dest.write_text(json.dumps(dict(flags=t['hits'],pairs=result,errors=errors)))
     print(dest.name,result,flush=True)
 b.close()

