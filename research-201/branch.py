import sys
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-191'))
from test import *
sys.path.insert(0,str(base))
modes=['escape','blur','capture','commit','idle']
steps=['start','moved','undo','preview','interrupt','release','return','redo','back','again','opened']
def trial(tab,name,r,mode):
 p=tab()
 p.set_default_timeout(5400)
 p.wait_for_timeout(730)
 pick(p,name,'workbench')
 a=r['start']=coords(p,name)
 v=r['moved']=press(p,name,'ArrowRight')
 r['undo']=press(p,name,'Control+z')
 r['ready']=change(a,v,0) and r['undo']==a
 p.evaluate("""()=>{window.events201=[];for(const t of ['pointerdown','pointerup','gotpointercapture','lostpointercapture','blur'])window.addEventListener(t,e=>{if(t!=='blur'||e.target===window)events201.push([t,e.pointerId,e.isTrusted])},true)}""")
 if mode!='idle':
  x,y=(settings(name).get('point') or locate(p))[:2]
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(x+45,y+21,steps=11)
  r['preview']=coords(p,name)
  if mode=='escape':p.keyboard.press('Escape')
  if mode=='blur':p.evaluate("""()=>{let t=document.createElement('iframe');t.style='position:fixed;top:0;left:0;width:1px;height:1px';document.body.append(t);t.contentWindow.focus()}""")
  if mode=='capture':
   r['captured']=p.evaluate("""()=>{const id=events201.find(e=>e[0]==='pointerdown')[1];const target=Array.from(document.querySelectorAll('*')).find(e=>e.hasPointerCapture(id));if(target)target.releasePointerCapture(id);return !!target}""")
   p.mouse.move(x+47,y+23)
  r['interrupt']=coords(p,name)
  r['beforeUp']=p.evaluate('events201')
  p.mouse.up()
  p.mouse.move(x+65,y+33)
  r['release']=coords(p,name)
 else:
  for k in ['preview','interrupt','release']:r[k]=coords(p,name)
  r['beforeUp']=[]
 r['events']=p.evaluate('events201')
 r['verified']=any(e[0]==('blur' if mode=='blur' else 'lostpointercapture') and e[2] for e in r['beforeUp']) if mode in ('blur','capture') else True
 pick(p,name,'workbench')
 r['return']=coords(p,name)
 for k,key in [('redo','Control+Shift+z'),('back','Control+z'),('again','Control+Shift+z')]:r[k]=press(p,name,key)
 p.wait_for_timeout(550)
 p.reload()
 p.wait_for_timeout(820)
 r['opened']=coords(p,name)
 end=r['release'] if mode=='commit' else v
 r['picked']=mode=='idle' or change(a,r['preview'],1)
 r['stable']=(change(a,end,1) and r['return']==end) if mode=='commit' else r['interrupt']==r['release']==r['return']==a
 r['history']=r['redo']==end and r['back']==a and r['again']==end
 r['pass']=all(r[k] for k in ['ready','picked','verified','stable','history'])
 r['saved']=r['opened']==end
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('show*.html')):
   if sys.argv[1] not in f.stem:continue
   for mode in modes:
    path=base/(f.stem+'.'+mode)
    if path.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:trial(tab,f.stem,r,mode)
     except Exception as ex:r['issue']=repr(ex)[:180]
     path.write_text(json.dumps(r))
     print(f.stem,mode,[r.get(k) for k in ['ready','picked','verified','stable','history','saved','issue']],flush=True)
  b.close()
