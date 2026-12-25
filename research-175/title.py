import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-117').resolve()))
from navigation import *
def trial(tab,r,mode):
 p=setup(tab)
 p.set_default_timeout(3800)
 t=p.locator('input:not([type]):visible,input[type=text]:visible,textarea:visible,[contenteditable=true]:visible').first
 def focus():
  if not t.count():p.get_by_role('button',name=re.compile('edit|rename',re.I)).first.click()
  t.focus()
 def value():return t.evaluate('e=>e.value??e.innerText').strip()
 def state(k):
  p.wait_for_timeout(250)
  r[k]=[coordinates(p),value() if t.count() else None]
 name_button(p).click()
 focus()
 state('start')
 old=r['start'][1]
 t.press('Control+End')
 p.keyboard.insert_text(' Fine')
 state('typed')
 assert r['typed'][1]==old+' Fine'
 name_button(p).click()
 if mode=='hold':
  for i in range(5):p.keyboard.down('ArrowRight')
  p.keyboard.up('ArrowRight')
 else:p.keyboard.press('ArrowRight')
 state('move')
 focus()
 state('return')
 t.press('Control+z')
 state('textUndo')
 name_button(p).click()
 p.keyboard.press('Control+z')
 state('sceneUndo')
 focus()
 t.press('Control+Shift+z')
 state('textRedo')
 name_button(p).click()
 p.keyboard.press('Control+Shift+z')
 state('sceneRedo')
 focus()
 state('final')
 a=r['start'][0]
 b=r['move'][0]
 r['movement']=isolated(a,b) and r['typed'][0]==a and r['return']==[b,old+' Fine']
 r['title']=r['textUndo']==[b,old]
 r['scene']=r['sceneUndo'][0]==a
 r['redo']=r['textRedo']==[a,old+' Fine'] and r['final']==[b,old+' Fine']
 r['pass']=all(r[k] for k in ['movement','title','scene','redo'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  matches(f)
  for mode in ['tap','hold']:
   dest=Path(f.stem+'.'+mode+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors,source=sha(f.read_bytes()))
    try:trial(tab,r,mode)
    except Exception as ex:r['issue']=repr(ex)[:150]
    dest.write_text(json.dumps(r))
    print(f.stem,mode,r.get('title'),r.get('scene'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
