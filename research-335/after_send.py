from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-335'))
from choices import *
dest=lab/'after_send'
dest.mkdir(exist_ok=True)
def trial(tab,name,d,s,mode,r):
 p=tab()
 p.add_init_script("(()=>{if(window!==top)return;localStorage.clear();for(const [key,v] of "+json.dumps(d['pairs'])+")localStorage.setItem(key,v)})()")
 p.reload(timeout=17000)
 p.wait_for_timeout(850)
 p.set_default_timeout(5200)
 act(p,name,'home')
 step=dict(target=s['steps'][0]['target'])
 recover(p,name,'chat',step)
 sent=step['target'].strip()
 other=step['before'].strip()
 assert step['selected'].strip()==sent and sent!=other
 act(p,name,'send')
 p.wait_for_timeout(500)
 follow='Cotton 891'
 r['steps']=[]
 def capture(key):
  t=loc(p,name,'chat')
  log=loc(p,name,'log').inner_text()
  r['steps'].append(dict(key=key,content=value(t),focus=t.evaluate('e=>e.ownerDocument.hasFocus()&&e.ownerDocument.activeElement===e'),copies=log.count(sent),wrong=other in log or follow in log))
 capture('send')
 p.keyboard.insert_text(follow)
 p.wait_for_timeout(340)
 capture('new')
 c=p.context.new_cdp_session(p)
 for key in ['Undo','Undo','Redo','Redo']:
  if mode=='keys':p.keyboard.press('Control+z' if key=='Undo' else 'Control+Shift+z')
  else:
   c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=[key]))
   c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
  p.wait_for_timeout(450)
  capture(key)
 p.close()
 p=start(tab,name)
 field(p,name,'chat')
 capture('fresh')
 values=[x['content'] for x in r['steps']]
 r['exact']=values==['',follow,'','',follow,follow,follow]
 r['revived']=any(sent in x for x in values)
 r['otherInComposer']=any(other in x for x in values)
 r['once']=all(x['copies']==1 and not x['wrong'] for x in r['steps'])
 r['alternativeMarkerStored']=other in json.dumps(saved(p))
 r['ok']=r['once'] and r['exact']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if len(sys.argv)>1 and sys.argv[1]!=name:continue
  src=folder/(name+'.chat.json')
  s=read(src.with_suffix('.choice'))
  if not s['ok']:continue
  f=out/(name+'.html')
  d=read(src)
  assert d['source']==matches(f)['output'] and s['seed']==sha(src.read_bytes())
  for mode in ['keys','browser']:
   path=dest/(name+'.'+mode+'.json')
   if path.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(name=name,mode=mode,source=d['source'],errors=errors)
    try:trial(tab,name,d,s,mode,r)
    except Exception as e:r['issue']=repr(e)[:200]
    path.write_text(json.dumps(r))
    print(name,mode,r.get('ok'),r.get('alternativeMarkerStored'),r.get('issue'),flush=True)
 b.close()
