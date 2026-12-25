from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-404'))
from score import *
data=here/'captures';data.mkdir(exist_ok=True)
modes={'enter':'start compose key commit sent reload'.split(),'close':'start compose reopen'.split()}
prefix='Gem 58 '
def trial(b,n,m):
 path=data/(n+'.'+m+'.json')
 if path.exists():return
 f=out/(n+'.html')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(850)
  r=dict(app=n,mode=m,source=matches(f)['output'],errors=errors)
  def snap(k):
   p.wait_for_timeout(380)
   log=locate(p,n,'log').text_content()
   r[k]=dict(values=readall(p,n),copies=log.count(prefix.strip()),final=log.count(prefix+'真鍮'),sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=73)))
  for k,t in zip(fields,['Steel clamp. ','Check clearance. ',prefix]):insert(p,n,k,t)
  t=locate(p,n,'chat');t.press('End')
  t.evaluate("""e=>{window.__ime=[];for(const k of ['keydown','compositionstart','compositionend','compositionupdate','input'])e.addEventListener(k,v=>window.__ime.push([k,v.isTrusted,v.isComposing,v.key,v.data]),true)}""")
  c=p.context.new_cdp_session(p)
  snap('start')
  c.send('Input.imeSetComposition',dict(text='しんちゅう',selectionStart=5,selectionEnd=5))
  snap('compose')
  if m=='enter':
   p.keyboard.press('Enter');snap('key')
   c.send('Input.insertText',dict(text='真鍮'));snap('commit')
  r['trace']=t.evaluate('e=>window.__ime')
  if m=='enter':
   click(p,n,'send');snap('sent')
   p.reload(timeout=18000);p.wait_for_timeout(810);show(p,n,'chat');snap('reload')
  else:
   p.close(run_before_unload=False);p=tab();p.wait_for_timeout(850);show(p,n,'chat');snap('reopen')
  path.write_text(json.dumps(r))
  print(n,m,[r[k]['values'][2] for k in modes[m]],[r[k]['copies'] for k in modes[m]],[v[:4] for v in r['trace'] if v[0]=='keydown'],errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in sys.argv[1:] or cfg:
   for m in modes:trial(b,n,m)
