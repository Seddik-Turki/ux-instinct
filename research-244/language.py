import sys
from pathlib import Path
lab=Path.cwd()
n=244
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from exercise import *
folder=lab/'language'
folder.mkdir(exist_ok=True)
old='42 — نراجع النسخة (Mix B)؟'
line=old.replace('النسخة','المسودة')
second='Room 47, take two.'
content=line+'\n'+second
def trial(tab,name,r):
 def start():
  p=tab()
  p.set_default_timeout(6800)
  p.wait_for_timeout(840)
  interact(p,'home',name)
  return p
 def composer():return fields(p,name)[1]
 def log():return getloc(p,'log',name)
 def markerCount():return log().inner_text().count('نراجع')
 def inspect(t):
  return t.evaluate("""e=>{const c=getComputedStyle(e);return {tag:e.tagName,dir:e.getAttribute('dir'),direction:c.direction,bidi:c.unicodeBidi,align:c.textAlign,space:c.whiteSpace}}""")
 p=start()
 t=composer()
 t.click()
 assert not t.input_value() and not markerCount()
 p.keyboard.insert_text(old)
 r['initial']=t.input_value()==old
 lo=old.index('النسخة')
 t.evaluate('(e,a)=>e.setSelectionRange(a[0],a[1])',[lo,lo+len('النسخة')])
 p.keyboard.insert_text('المسودة')
 r['middle']=t.input_value()==line
 r['caret']=t.evaluate('e=>[e.selectionStart,e.selectionEnd]')==[lo+len('المسودة')]*2
 t.press('Control+End')
 t.press('Shift+Enter')
 p.keyboard.insert_text(second)
 p.wait_for_timeout(330)
 r['multiline']=t.input_value()==content and markerCount()==0
 r['draftStyle']=inspect(t)
 if not r['multiline']:
  r['pass']=False
  r['unsupported']='Shift+Enter did not produce the requested two-line draft'
  t.screenshot(path=folder/(name+'.draft.png'))
  return
 t.screenshot(path=folder/(name+'.draft.png'))
 interact(p,'other',name)
 r['isolated']=composer().input_value()=='' and markerCount()==0
 interact(p,'home',name)
 r['returned']=composer().input_value()==content
 p.close()
 p=start()
 t=composer()
 r['reopened']=t.input_value()==content
 r['reentered']=not r['reopened']
 if r['reentered']:
  t.fill('')
  t.click()
  p.keyboard.insert_text(content)
 assert t.input_value()==content
 getloc(p,'send',name).click()
 p.wait_for_timeout(680)
 r['once']=markerCount()==1
 r['clear']=composer().input_value()==''
 r['text']=line in log().text_content() and second in log().text_content()
 r['lines']=content in log().inner_text()
 r['messageStyle']=log().evaluate("""e=>{
 let x=e;while([...x.children].some(t=>t.textContent.includes('نراجع')))x=[...x.children].find(t=>t.textContent.includes('نراجع'));
 const c=getComputedStyle(x);return {tag:x.tagName,dir:x.getAttribute('dir'),direction:c.direction,bidi:c.unicodeBidi,align:c.textAlign,space:c.whiteSpace}
 }""")
 log().screenshot(path=folder/(name+'.sent.png'))
 interact(p,'other',name)
 r['destination']=r['once'] and markerCount()==0
 r['pass']=all(r[k] for k in ['initial','middle','caret','multiline','isolated','returned','reopened','once','clear','text','lines','destination'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  path=folder/(name+'.json')
  if path.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors,source=matches(f)['output'])
   try:trial(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:180]
   path.write_text(json.dumps(r))
   print(n,name,r.get('pass'),r.get('issue'),flush=True)
 b.close()
