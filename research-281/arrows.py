import sys,json
from pathlib import Path
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from workflow import *
where=lab/f'keys-{n}'
where.mkdir(exist_ok=True)
def test(tab,name,k):
 p=start(tab,name)
 t=field(p,name,k)
 t.click()
 t.press('Control+a')
 p.keyboard.insert_text('Harbor\nBeacon')
 p.wait_for_timeout(470)
 def snapshot():
  return t.evaluate("e=>[e===document.activeElement,e.selectionStart,e.selectionEnd,e.value==='Harbor\\nBeacon']")
 steps={}
 for key in ['Control+Home','ArrowRight','Shift+ArrowRight','ArrowLeft','Control+End','ArrowUp','ArrowDown']:
  p.keyboard.press(key)
  p.wait_for_timeout(100)
  steps[key]=snapshot()
 p.close()
 exact=[(0,0),(1,1),(1,2),(1,1),(13,13)]
 ok=all(x[0] and x[3] for x in steps.values()) and all(x[1:3]==list(y) for x,y in zip(steps.values(),exact)) and steps['ArrowUp'][1]<=6 and steps['ArrowDown'][1]>=7
 return dict(ok=ok,steps=steps)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if n==280 and 'control' in name:continue
  f=out/(name+'.html')
  dest=where/(name+'.json')
  if dest.exists() or not f.with_suffix('.peer').exists():continue
  r=dict(source=matches(f)['output'])
  for k in ['chat','note']:
   with application(b,f,1280) as (tab,errors):
    try:r[k]=test(tab,name,k)
    except Exception as e:r[k]=dict(issue=repr(e)[:145])
    r[k]['errors']=errors
  dest.write_text(json.dumps(r))
  print(name,[(k,r[k].get('ok'),r[k].get('issue')) for k in ['chat','note']],flush=True)
 b.close()
