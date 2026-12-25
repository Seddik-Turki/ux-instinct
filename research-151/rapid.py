from pathlib import Path
import sys
base=Path('../research-150').resolve()
sys.path.insert(0,str(base))
from workflow import *
def trial(tab,name,r,care):
 p=tab()
 p.set_default_timeout(4600)
 p.wait_for_timeout(500)
 interact(p,'home',name)
 write(p,fields(p,name)[1],draft)
 getloc(p,'send',name).click()
 t=fields(p,name)[1]
 if care:
  if 'edit' in cfg[name] and not fields(p,name)[0].is_visible():getloc(p,'edit',name).click()
  t=fields(p,name)[0]
  t.click()
  p.keyboard.press('Control+Home')
 txt='Dahlia 386'
 p.keyboard.type(txt,delay=34)
 p.wait_for_timeout(680)
 r['value']=t.input_value()[:len(txt)]
 r['focused']=t.evaluate('el=>document.activeElement===el && document.hasFocus()')
 r['chat']=fields(p,name)[1].input_value()
 r['typed']=r['value']==txt
 if care:commit(p,name)
 p.wait_for_timeout(600)
 transcript=getloc(p,'log',name).inner_text()
 r['first']=transcript.count(draft)
 r['leak']=txt in transcript
 r['pass']=r['typed'] and r['focused'] and r['first']==1 and not r['leak'] and r['chat']==('' if care else txt)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if sys.argv[1] not in name:continue
  f=out/(name+'.html')
  matches(f)
  dest=Path(name+'.json')
  if dest.exists():continue
  rows={}
  for mode in ['rapid','care']:
   with application(b,f,1280) as (tab,errors):
    r=rows[mode]=dict(errors=errors)
    try:trial(tab,name,r,mode=='care')
    except Exception as e:r['issue']=repr(e)[:160]
  dest.write_text(json.dumps(rows,indent=2))
  print(name,[(k,r.get('pass'),r.get('issue')) for k,r in rows.items()],flush=True)
 b.close()
