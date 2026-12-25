import sys
from pathlib import Path
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from workflow import *
where=lab/f'focus-{n}'
where.mkdir(exist_ok=True)
def test(tab,name,r):
 p=start(tab,name)
 t=field(p,name,'chat')
 write(p,t,draft)
 def take(k):
  t=loc(p,name,'chat')
  text=loc(p,name,'log').inner_text()
  r[k]=dict(chat=value(t),focused=t.evaluate("e=>document.hasFocus()&&document.activeElement===e"),count=text.count(draft),leak=second in text)
 take('before')
 loc(p,name,'send').click(timeout=8000)
 p.wait_for_timeout(100)
 take('click')
 p.keyboard.type(second,delay=55)
 p.wait_for_timeout(950)
 take('typed')
 p.keyboard.press('ArrowLeft')
 p.keyboard.press('Shift+ArrowLeft')
 p.wait_for_timeout(200)
 take('selected')
 r['range']=loc(p,name,'chat').evaluate('e=>[e.selectionStart,e.selectionEnd]')
 p.close()
 p=start(tab,name)
 field(p,name,'chat')
 take('opened')
 r['setup']=r['before']['chat']==draft and r['before']['focused']
 r['typedOK']=r['typed']['chat']==second and r['typed']['count']==1 and not r['typed']['leak']
 r['selection']=r['selected']['focused'] and r['range']==[6,7]
 r['restored']=r['opened']['count']==1 and r['opened']['chat']==second and not r['opened']['leak']
 r['pass']=all(r[k] for k in ['setup','typedOK','selection','restored'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if n==280 and 'control' in name:continue
  f=out/(name+'.html')
  dest=where/(name+'.json')
  if dest.exists() or not f.with_suffix('.peer').exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors,source=matches(f)['output'])
   try:test(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:190]
   dest.write_text(json.dumps(r))
   print(n,name,r.get('setup'),r.get('typedOK'),r.get('selection'),r.get('restored'),r.get('issue'),flush=True)
 b.close()
