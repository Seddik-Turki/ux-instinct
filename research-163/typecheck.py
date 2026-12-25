from pathlib import Path
import sys
base=Path('../research-163').resolve()
sys.path.insert(0,str(base))
from exercise import *
def trial(tab,name,r,count,old,new):
 p=tab()
 p.set_default_timeout(4800)
 p.wait_for_timeout(500)
 interact(p,'home',name)
 def t():return fields(p,name)[1]
 def typeit(s):
  t().click()
  p.keyboard.type(s,delay=48)
  p.wait_for_timeout(300)
  assert t().input_value()==s
 typeit(old)
 t().evaluate('el=>el.dataset.beforeSend="yes"')
 getloc(p,'send',name).click()
 p.wait_for_timeout(850)
 r['sameNode']=t().get_attribute('data-before-send')=='yes'
 r['cleared']=t().input_value()==''
 r['delivered']=getloc(p,'log',name).inner_text().count(old)
 typeit(new)
 t().evaluate("""el=>{window._events161=[];for(let k of ['beforeinput','input'])el.addEventListener(k,e=>window._events161.push([e.type,e.inputType,e.isTrusted,el.value]))}""")
 r['values']=[]
 for cmd in ['Control+z']*count+['Control+Shift+z']:
  p.keyboard.press(cmd)
  p.wait_for_timeout(320)
  r['values'].append(t().input_value())
 r['events']=t().evaluate('el=>window._events161')
 r['revived']=any(old in v for v in r['values'])
 r['pass']=r['delivered']==1 and r['cleared'] and r['values']==['']*count+[new]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  matches(f)
  dest=f.with_suffix('.cycle')
  if dest.exists():continue
  rows={}
  for label,count,old,new in [('once',1,'Signal 419','Iris 174'),('twice',2,'Signal 419','Iris 174'),('singleWord',2,'Violet','Terracotta')]:
   with application(b,f,1280) as (tab,errors):
    r=rows[label]=dict(errors=errors)
    try:trial(tab,name,r,count,old,new)
    except Exception as e:r['issue']=repr(e)[:185]
  dest.write_text(json.dumps(rows,indent=2))
  print(name,[x.get('values',x.get('issue')) for x in rows.values()],flush=True)
 b.close()

