import sys
from pathlib import Path
base=Path('../research-117').resolve()
sys.path.insert(0,str(base))
from navigation import *
def trial(tab,f,r,mode):
 p=setup(tab)
 x,y=points(f)
 name_button(p).click(timeout=3200)
 a=r['start']=coordinates(p)
 b=r['moved']=key(p,'ArrowRight')
 c=r['returned']=key(p,'Control+z')
 r['eligible']=isolated(a,b) and b[1][0]>a[1][0] and c==a
 if not r['eligible']:return
 move(p,x,y,-42,18)
 r['preview']=coordinates(p)
 r['dragged']=isolated(a,r['preview'])
 if mode=='escape':key(p,'Escape')
 if mode=='blur':p.evaluate("window.dispatchEvent(new Event('blur'))")
 if mode=='capture':
  r['released']=p.evaluate("""()=>{for(let e of document.querySelectorAll('*'))if(e.hasPointerCapture(1)){e.releasePointerCapture(1);return true}return false}""")
  p.mouse.move(x-46,y+21,steps=2)
 p.mouse.up()
 d=r['after']=coordinates(p)
 e=r['redo']=key(p,'Control+Shift+z')
 g=r['undo']=key(p,'Control+z')
 r['pass']=r['dragged'] and r.get('released',True) and g==a and (d==a and e==b if mode!='commit' else isolated(a,d) and d!=b and e==d)
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  if 'prior' in f.stem:continue
  matches(f)
  for mode in ['escape','capture','blur','commit']:
   dst=Path(f.stem+'.'+mode+'.json')
   if dst.exists():continue
   with application(browser,f,1280) as (tab,errors):
    r=dict(errors=errors,model=f.stem,mode=mode,sha=sha(f.read_bytes()))
    try:trial(tab,f,r,mode)
    except Exception as e:r['issue']=repr(e)[:150]
    dst.write_text(json.dumps(r))
    print(f.stem,mode,r.get('eligible'),r.get('pass'),r.get('issue'),flush=True)
    if r.get('eligible')==False:break
 browser.close()
