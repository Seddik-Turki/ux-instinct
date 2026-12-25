import sys
from pathlib import Path
lab=Path.cwd()
rev=sys.argv[1]
sys.path.insert(0,str(lab.parent/('research-'+rev)))
from test import *
def trial(p,f,r,action):
 n=f.stem
 p.set_default_timeout(5500)
 p.wait_for_timeout(810)
 r['start']=coords(p,n)
 p.mouse.click(*locate(p)[:2])
 r['picked']=coords(p,n)
 r['first']=press(p,n,'ArrowRight')
 r['second']=press(p,n,'ArrowRight')
 r['back']=press(p,n,'Control+z')
 x,y=locate(p)[:2]
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x-52,y+17,steps=8)
 r['preview']=coords(p,n)
 if action=='escape':p.keyboard.press('Escape')
 else:
  p.evaluate("""()=>{const f=document.createElement('iframe');f.id='switch-user';f.style='position:fixed;right:0;bottom:0;width:2px;height:2px';window.lost=[];window.addEventListener('blur',e=>lost.push(e.isTrusted));window.wasFocused=document.activeElement;document.body.append(f);f.contentWindow.focus()}""")
  r['lost']=p.evaluate("lost")
 r['cancelled']=coords(p,n)
 p.mouse.move(x+20,y+40,steps=3)
 p.mouse.up()
 if action=='blur':p.evaluate("()=>{wasFocused.focus({preventScroll:true});document.getElementById('switch-user').remove()}")
 p.wait_for_timeout(380)
 r['released']=coords(p,n)
 r['redo']=press(p,n,'Control+Shift+z')
 r['undo']=press(p,n,'Control+z')
 p.reload(timeout=15000)
 p.wait_for_timeout(930)
 r['restored']=coords(p,n)
 r['keys']=r['picked']==r['start'] and change(r['start'],r['first'],1) and change(r['first'],r['second'],1)
 r['history']=r['keys'] and r['back']==r['first']
 r['drag']=change(r['back'],r['preview'],1)
 r['event']=action=='escape' or r['lost']==[True]
 r['rollback']=r['event'] and r['drag'] and r['back']==r['cancelled']==r['released']
 r['keptRedo']=r['history'] and r['rollback'] and r['redo']==r['second'] and r['undo']==r['first']
 r['ok']=r['keptRedo'] and r['restored']==r['first']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if rev=='310' and 'control' in f.stem:continue
  for action in ['escape','blur']:
   dest=lab/(rev+'-'+f.stem+'.'+action+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors,name=f.stem,rev=rev,action=action)
    try:trial(tab(),f,r,action)
    except Exception as ex:r['issue']=repr(ex)[:230]
    dest.write_text(json.dumps(r))
    print(rev,f.stem,action,*[r.get(k) for k in ['keys','history','drag','rollback','keptRedo','ok','issue']],flush=True)
 b.close()
