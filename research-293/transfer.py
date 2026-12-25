from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-284'))
from test import *
def trial(p,name,r):
 p.wait_for_timeout(850)
 p.set_default_timeout(4800)
 t=p.locator(settings(name).get('title','input:not([type]):visible,input[type=text]:visible,[contenteditable=true]:visible')).first
 text=lambda:t.evaluate('e=>e.value??e.innerText')
 p.mouse.click(*locate(p)[:2])
 r['start']=coords(p,name)
 for j in range(3):
  p.keyboard.down('ArrowRight')
  r[str(j)]=coords(p,name)
 t.click()
 p.keyboard.up('ArrowRight')
 r['original']=text()
 p.keyboard.press('Control+End')
 p.keyboard.insert_text('XYZ')
 p.keyboard.press('ArrowLeft')
 p.keyboard.press('Shift+ArrowLeft')
 p.keyboard.insert_text('9')
 r['edited']=text()
 r['textUndo']=press(p,name,'Control+z')
 r['undoTitle']=text()
 r['textRedo']=press(p,name,'Control+Shift+z')
 r['redoTitle']=text()
 p.mouse.click(*locate(p)[:2])
 r['tap']=press(p,name,'ArrowRight')
 r['undoTap']=press(p,name,'Control+z')
 r['undoHold']=press(p,name,'Control+z')
 r['afterTitle']=text()
 r['setup']=all(change(r[x],r[y],1) for x,y in [('start','0'),('0','1'),('1','2'),('textRedo','tap')])
 r['typing']=r['edited']==r['original']+'X9Z'==r['redoTitle'] and r['undoTitle']==r['original']+'XYZ'
 r['isolated']=r['textUndo']==r['textRedo']==r['2'] and r['afterTitle']==r['edited']
 r['grouped']=r['undoTap']==r['2'] and r['undoHold']==r['start']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  dest=lab/(f.stem+'.json')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors,source=matches(f)['output'])
   try:trial(tab(),f.stem,r)
   except Exception as e:r['issue']=repr(e)[:180]
   dest.write_text(json.dumps(r))
   print(f.stem,*[r.get(k) for k in ['setup','typing','isolated','grouped','issue']],flush=True)
 b.close()
