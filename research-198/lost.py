import sys
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-191'))
from test import *
sys.path.insert(0,str(base))
modes=['blur','switch','same']
def trial(tab,name,r,mode):
 p=tab()
 p.set_default_timeout(5900)
 p.wait_for_timeout(720)
 pick(p,name,'cabinet')
 a=r['start']=coords(p,name)
 p.evaluate("""()=>{window.logKeys=[];for(let k of ['keydown','keyup','blur'])window.addEventListener(k,e=>{if(k==='blur'||e.key==='ArrowRight')logKeys.push([k,e.key,e.isTrusted,!!e.repeat])})}""")
 p.keyboard.down('ArrowRight')
 for _ in range(4):p.keyboard.down('ArrowRight')
 h=r['held']=coords(p,name)
 if mode=='blur':
  p.evaluate("""()=>{let f=document.createElement('iframe'); f.id='externalPanel';f.style='position:fixed;left:0;top:0;width:2px;height:2px';document.body.append(f);f.contentWindow.focus()}""")
  p.wait_for_timeout(320)
  p.keyboard.up('ArrowRight')
  p.wait_for_timeout(240)
 else:p.keyboard.up('ArrowRight')
 r['events']=p.evaluate('logKeys')
 r['lost']=not any(e[0]=='keyup' for e in r['events']) and any(e[0]=='blur' and e[2] for e in r['events'])
 r['trusted']=sum(e[0]=='keydown' and e[2] for e in r['events'])==5
 assert r['trusted'] and r['lost']==(mode=='blur'),r['events']
 target='workbench' if mode=='switch' else 'cabinet'
 pick(p,name,target)
 r['returned']=coords(p,name)
 r['next']=v=press(p,name,'ArrowRight')
 r['undo1']=press(p,name,'Control+z')
 r['undo2']=press(p,name,'Control+z')
 r['redo1']=press(p,name,'Control+Shift+z')
 r['redo2']=press(p,name,'Control+Shift+z')
 p.wait_for_timeout(650)
 p.reload()
 p.wait_for_timeout(840)
 r['opened']=coords(p,name)
 r['clean']=change(a,h,1) and h==r['returned'] and change(h,v,0 if mode=='switch' else 1)
 r['history']=r['clean'] and r['undo1']==h and r['undo2']==a and r['redo1']==h and r['redo2']==v
 r['recovered']=r['clean'] and r['opened']==v
 r['pass']=r['history'] and r['recovered']
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('*.html')):
   if sys.argv[1] not in f.stem:continue
   for mode in modes:
    path=base/(f.stem+'.'+mode)
    if path.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:trial(tab,f.stem,r,mode)
     except Exception as ex:r['issue']=repr(ex)[:180]
     path.write_text(json.dumps(r))
     print(f.stem,mode,r.get('history'),r.get('recovered'),r.get('issue'),flush=True)
  b.close()
