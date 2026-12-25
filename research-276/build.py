from pathlib import Path
import sys,json
lab=Path.cwd()
src=lab.parent/'research-270'
sys.path.insert(0,str(src))
from legibility import *
f=src/'outputs/show2-astra-control.html'
assert matches(f)['output']=='500dc1eb6c4b55247c13eb4f26a20f40d4e0e852cee834f18188aba1aac28c50'
s=f.read_bytes().decode()
a='.hint{bottom:28px;left:22px;transform:none}'
assert s.count(a)==1
rows=[]
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for stem,html in [('original',s),('adjusted',s.replace(a,'.hint{bottom:28px;left:110px;transform:none;gap:9px}'))]:
  path=lab/(stem+'.html')
  path.write_bytes(html.encode())
  path.with_suffix('.json').write_text(json.dumps(dict(output=sha(path.read_bytes()))))
  with application(browser,path,1280) as (tab,errors):
   p=tab()
   p.add_init_script(probe)
   p.reload()
   p.wait_for_timeout(840)
   for w in [320,390,579,580,581,590,600,640,700,768,799,800,801,900,1100,1101,1280]:
    r=audit(p,w)
    d=p.evaluate("""()=>{
     const rect=s=>document.querySelector(s).getBoundingClientRect(),h=rect('.hint'),z=rect('.zoom'),c=rect('canvas');
     const x=c.left+(c.width<580?42:57),y=c.bottom-(c.width<580?34:49),r=c.width<580?31:40;
     const gap=(a,b)=>Math.max(a.left-b.right,b.left-a.right,a.top-b.bottom,b.top-a.bottom);
     return {zoom:gap(h,z),axis:gap(h,{left:x-r,right:x+r,top:y-r,bottom:y+r}),left:h.left,right:h.right}
    }""")
    rows.append(dict(version=stem,w=w,mixed=r['mixed'],**d))
    if w in [581,600,768,800,801]:p.screenshot(path=lab/f'{stem}-{w}.jpg',quality=90)
   assert not errors
 browser.close()
Path('fit.json').write_text(json.dumps(rows,indent=2))
for r in rows:
 if min(r['zoom'],r['axis'],r['left'],r['w']-r['right'])<0 or r['mixed']:print(r['version'],r['w'],round(r['zoom']),round(r['axis']),len(r['mixed']))

