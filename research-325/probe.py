from pathlib import Path
import sys
lab=Path.cwd()
n=325
from workflow import *
folder=lab/"conflicts"
folder.mkdir(exist_ok=True)
one='Birch 416 '
two='Hazel 527 '
def inspectUI(t):
 return t.evaluate("""t=>Array.from(t.ownerDocument.querySelectorAll('button,select,input[type=radio],summary,[role=button]')).filter(e=>e.getClientRects().length).map(e=>[e.tagName,e.id,(e.innerText||e.title||e.getAttribute('aria-label')||'').slice(0,62)])""")
def exercise(tab,name,k,r):
 a=start(tab,name)
 b=start(tab,name)
 x=field(a,name,k)
 y=field(b,name,k)
 initial=value(x)
 assert initial==value(y)
 def state(t):
  s=value(t)
  return dict(a=s==one+initial,b=s==two+initial,first=one in s,second=two in s,preedit='かば' in s,original=s==initial)
 x.click()
 x.press('Control+Home')
 x.evaluate("""e=>{window.ev=[];for(const k of ['compositionstart','compositionend','input','blur'])e.addEventListener(k,v=>window.ev.push([k,v.isTrusted,v.isComposing]))}""")
 c=a.context.new_cdp_session(a)
 c.send('Input.imeSetComposition',dict(text='かば',selectionStart=2,selectionEnd=2))
 a.wait_for_timeout(510)
 r['pre']=state(x)
 r['base']=state(y)
 write(b,y,two)
 r['other']=state(y)
 if k=='note':save(b,name)
 b.wait_for_timeout(680)
 r['waiting']=state(x)
 c.send('Input.insertText',dict(text=one))
 a.wait_for_timeout(840)
 r['events']=x.evaluate('e=>window.ev')
 r['committed']=state(x)
 if k=='note':save(a,name)
 a.wait_for_timeout(500)
 a.close()
 b.close()
 z=tab()
 z.wait_for_timeout(680)
 r['pairs']=saved(z)
 r['initial']=initial
 act(z,name,'home')
 u=field(z,name,k)
 z.wait_for_timeout(570)
 r['final']=state(u)
 r['controls']=inspectUI(u)
 store=json.dumps(saved(z),ensure_ascii=False)
 r['stored']=[one.strip() in store,two.strip() in store]
 r['setup']=r['pre']['preedit'] and r['base']['original'] and r['other']['b'] and r['waiting']['preedit'] and r['events'][0][:2]==['compositionstart',True] and any(e[0]=='compositionend' for e in r['events'])
 z.screenshot(path=folder/(name+'.'+k+'.jpg'),quality=88,full_page=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  for k in ['chat','note']:
   dest=folder/(name+'.'+k+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:exercise(tab,name,k,r)
    except Exception as e:r['issue']=repr(e)[:185]
    dest.write_text(json.dumps(r,ensure_ascii=False),encoding='utf8')
    print(n,name,k,r.get('setup'),r.get('stored'),r.get('issue'),flush=True)
 b.close()
