import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-117').resolve()))
from navigation import *
def run_case(tab,f,r,mode):
 p=setup(tab)
 x,y=points(f)
 r['start']=a=coordinates(p)
 name_button(p).click(timeout=3600)
 for _ in range(7):p.keyboard.down('ArrowRight')
 p.keyboard.up('ArrowRight')
 r['first']=first=coordinates(p)
 r['undo']=before=key(p,'Control+z')
 r['ready']=isolated(a,first) and before==a
 p.evaluate("""()=>{window.__blur164=[];addEventListener('blur',e=>window.__blur164.push(e.isTrusted))}""")
 point=p.locator('canvas').first.evaluate(find)[0]
 if point:x,y=point[:2]
 move(p,x,y,-38,16)
 r['preview']=held=coordinates(p)
 r['picked']=isolated(before,held)
 if mode=='hold':p.keyboard.press('Escape')
 if mode=='blur':
  p.evaluate("""()=>{const f=document.createElement('iframe');f.id='elsewhere';f.style='position:fixed;width:1px;height:1px;top:0;left:0';document.body.append(f);f.contentWindow.focus()}""")
  p.wait_for_timeout(280)
  p.locator('canvas').first.evaluate('e=>{window.focus();e.focus()}')
  r['blur']=p.evaluate('window.__blur164')
 if mode=='capture':
  p.locator('canvas').first.evaluate('e=>{if(e.hasPointerCapture(1))e.releasePointerCapture(1)}')
  p.mouse.move(x-39,y+17)
 p.wait_for_timeout(200)
 p.mouse.up()
 r['release']=end=coordinates(p)
 r['redo']=redo=key(p,'Control+Shift+z')
 r['back']=key(p,'Control+z')
 r['again']=key(p,'Control+Shift+z')
 r['rolled']=end==before
 if mode=='commit':
  r['correct']=end!=first and isolated(a,end) and redo==end and r['back']==a and r['again']==end
 else:r['correct']=r['rolled'] and redo==first and r['back']==a and r['again']==first
 r['pass']=r['ready'] and r['picked'] and r['correct']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  if sys.argv[1] not in f.stem:continue
  matches(f)
  for mode in ['hold']:
   dest=Path(f.stem+'.'+mode+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors,source=sha(f.read_bytes()))
    try:run_case(tab,f,r,mode)
    except Exception as e:r['issue']=repr(e)[:150]
    dest.write_text(json.dumps(r,indent=2))
    print(f.stem,mode,r.get('ready'),r.get('picked'),r.get('pass'),r.get('issue'),flush=True)
 b.close()



