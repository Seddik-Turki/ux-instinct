import sys,json
from pathlib import Path
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from test import *
folder=lab/'direct'
folder.mkdir(exist_ok=True)
def trial(p,f,r,mode):
 name=f.stem
 p.set_default_timeout(7000)
 p.wait_for_timeout(850)
 def snap(label):
  r[label]=coords(p,name)
  r['parsed'+label]=r[label]
  r[label]=p.locator('.piece').evaluate_all("""els=>els.map(e=>['.x','.z'].map(k=>Number(e.querySelector(k).textContent)))""")
  if label in ['preview','resized','tiny']:
   p.screenshot(path=folder/(name+'.'+mode+label+'.jpg'),quality=82)
 snap('start')
 x,y=(settings(name).get('point') or locate(p))[:2]
 r['point']=[x,y]
 p.mouse.click(x,y)
 snap('selected')
 p.evaluate('''()=>{window.diagnostic=[];for(const type of ['keydown','keyup'])window.addEventListener(type,e=>diagnostic.push([type,e.isTrusted,e.key,e.repeat]),true)}''')
 right,up='ArrowRight','ArrowUp'
 p.keyboard.down(right)
 snap('preview')
 if mode=='fixed':p.keyboard.up(right)
 p.keyboard.down(up)
 snap('resized')
 p.keyboard.up(right if mode=='narrow' else up)
 p.keyboard.down(right)
 snap('tiny')
 if mode=='narrow':p.keyboard.up(up)
 p.keyboard.up(right)
 snap('release')
 r['events']=p.evaluate('diagnostic')
 r['trusted']=len(r['events'])==6 and all(tr and not rep for _,tr,k,rep in r['events']) and [k for t,_,k,_ in r['events'] if t=='keydown']==[right,up,right]
 r['picked']=change(r['selected'],r['preview'],1)
 r['undo']=press(p,name,'Control+z')
 r['undos']=[r['undo']]
 while len(r['undos'])<3 and r['undos'][-1]!=r['selected']:r['undos'].append(press(p,name,'Control+z'))
 r['base']=r['undos'][-1]
 for i in r['undos']:r['redo']=press(p,name,'Control+Shift+z')
 r['history']=r['base']==r['selected'] and r['redo']==r['release'] and change(r['selected'],r['release'],1)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if len(sys.argv)>2 and sys.argv[2] not in f.stem:continue
  for mode in ['fixed','narrow']:
   dest=folder/(f.stem+'.'+mode)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:trial(tab(),f,r,mode)
    except Exception as ex:r['issue']=repr(ex)[:190]
    dest.write_text(json.dumps(r))
    print(n,f.stem,mode,r.get('picked'),r.get('trusted'),r.get('issue'),flush=True)
 b.close()
