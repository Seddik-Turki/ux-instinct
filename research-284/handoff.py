from test import *
def trial(p,f,r):
 name=f.stem
 p.wait_for_timeout(740)
 r['start']=coords(p,name)
 p.mouse.click(*locate(p)[:2])
 r['picked']=coords(p,name)
 p.keyboard.down('ArrowRight')
 p.keyboard.down('ArrowRight')
 r['keys']=coords(p,name)
 x,y=locate(p)[:2]
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+47,y+21,steps=9)
 r['preview']=coords(p,name)
 # Blur while the key and pointer are both down. Release both in the other frame.
 p.evaluate("""()=>{window.loss=[];window.addEventListener('blur',e=>loss.push(e.isTrusted));let f=document.createElement('iframe');f.style='position:fixed;left:0;top:0;width:1px;height:1px';document.body.append(f);f.contentWindow.focus()}""")
 p.keyboard.up('ArrowRight')
 r['blur']=coords(p,name)
 p.mouse.up()
 p.wait_for_timeout(670)
 r['released']=coords(p,name)
 r['loss']=p.evaluate('window.loss')
 p.reload(timeout=18000)
 p.wait_for_timeout(940)
 r['restored']=coords(p,name)
 r['moved']=r['start']==r['picked'] and change(r['start'],r['keys'],1)
 r['drag']=change(r['keys'],r['preview'],1)
 r['ready']=bool(r['loss']) and all(r['loss']) and r['moved'] and r['drag']
 r['cancel']=r['ready'] and r['blur']==r['released']==r['keys']
 r['durable']=r['ready'] and r['restored']==r['keys']
 r['ok']=r['cancel'] and r['durable']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  dest=f.with_suffix('.handoff')
  if not f.with_suffix('.title').exists() or dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors,source=matches(f)['output'])
   try:trial(tab(),f,r)
   except Exception as e:r['issue']=repr(e)[:180]
   dest.write_text(json.dumps(r))
   print(f.stem,r.get('ready'),r.get('cancel'),r.get('durable'),r.get('issue'),flush=True)
 b.close()
