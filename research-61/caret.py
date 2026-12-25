from pathlib import Path
import sys,json,re
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'research-58'))
from extra import application,sync_playwright
def trial(tab,r):
 p=tab()
 p.locator('textarea').first.fill('Posters')
 f=p.locator('textarea').last
 f.fill('Red triangles on cream')
 f.press('Control+Home')
 for _ in range(4):f.press('ArrowRight')
 assert f.evaluate("e=>e.selectionStart===4&&e.selectionEnd===4")
 p.wait_for_timeout(1450)
 p.close()
 q=tab()
 q.wait_for_timeout(320)
 r['initial']=q.evaluate("document.activeElement.tagName")
 target=q.locator('textarea').last
 r['text']=target.input_value()=='Red triangles on cream'
 btn=q.get_by_role('button',name=re.compile('continue|resume|return|pick up',re.I))
 if btn.count():
  r['path']='continue'
  btn.first.click()
 else:
  r['path']='tab'
  for i in range(5):
   if target.evaluate('e=>document.activeElement===e'):break
   q.keyboard.press('Tab')
 q.wait_for_timeout(200)
 r['range']=target.evaluate("e=>[e===document.activeElement,e.selectionStart,e.selectionEnd]")
 q.keyboard.insert_text('and blue ')
 r['insert']=target.input_value()=='Red and blue triangles on cream'
 q.locator('form button').filter(has_text='Register').first.click()
 q.wait_for_timeout(520)
 q.close()
 x=tab()
 r['empty']=x.locator('textarea').evaluate_all('xs=>xs.length===2&&xs.every(t=>!t.value)') and not x.get_by_role('button',name=re.compile('continue|resume',re.I)).count()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted((root/'host').glob('*.html')):
  dest=f.with_suffix('.caret')
  if dest.exists():continue
  d={}
  for w in [390,1280]:
   r=d[w]={}
   try:
    with application(b,f,w) as (tab,errs):
     r['errors']=errs
     trial(tab,r)
   except Exception as e:r['needsReview']=str(e)[:140]
  dest.write_text(json.dumps(d,indent=2))
  print(f.stem,d[390],flush=True)
 b.close()
