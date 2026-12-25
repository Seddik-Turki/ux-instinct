from common import *
cfg=read(root/'selectors.json')
marker='Pollen 864 '
draft='Signal 419'
second='Pine 826'
def locator(p,sel):
 if sel.startswith('frame:'):
  frame,sel=sel[6:].split('|')
  p=p.frame_locator(frame)
 return p.locator(sel).first
def loc(p,n,k):return locator(p,cfg[n][k])
def act(p,n,k):
 if 'dismiss' in cfg[n] and k in ('home','other','toggle') and loc(p,n,'dismiss').is_visible():
  act(p,n,'dismiss')
  if k=='toggle':
   act(p,n,'doToggle')
   act(p,n,'home')
   return
 for sel in ([cfg[n][k]] if isinstance(cfg[n][k],str) else cfg[n][k]):
  t=locator(p,cfg[n]['toggleClick'] if k=='toggle' and 'toggleClick' in cfg[n] else sel)
  if t.evaluate('e=>e.tagName')=='SELECT':t.select_option(index=int(k=='other'))
  else:t.click(timeout=4000)
  p.wait_for_timeout(390)
def field(p,n,k):
 if 'closeChat' in cfg[n] and k=='note' and loc(p,n,'closeChat').is_visible():act(p,n,'closeChat')
 if k=='chat' and 'closeEdit' in cfg[n] and loc(p,n,'closeEdit').is_visible():act(p,n,'closeEdit')
 t=loc(p,n,k)
 if not t.is_visible() and k+'Tab' in cfg[n]:act(p,n,k+'Tab')
 if k=='note' and 'edit' in cfg[n] and (not t.is_visible() or t.evaluate('e=>e.readOnly')):act(p,n,'edit')
 t.wait_for(state='visible',timeout=4500)
 return t
def value(t):return t.evaluate('e=>e.value??e.innerText')
def write(p,t,s):
 t.click()
 t.press('Control+Home')
 p.keyboard.insert_text(s)
 p.wait_for_timeout(380)
def save(p,n):
 if 'save' in cfg[n] and loc(p,n,'save').is_visible() and loc(p,n,'save').is_enabled():act(p,n,'save')
 p.wait_for_timeout(760)
def start(tab,n):
 p=tab()
 p.set_default_timeout(5200)
 p.wait_for_timeout(750)
 act(p,n,'home')
 return p
def mode(p,n):
 t=loc(p,n,'toggle')
 return t.evaluate("""e=>[e.innerText,e.title,e.getAttribute('aria-label'),e.getAttribute('aria-checked'),e.getAttribute('aria-pressed'),e.matches('input')?e.checked:e.querySelector('input')?.checked,e.className]""")
def networkflag(m):
 # Status text and accessible descriptions can include changing queue counts.
 for i in (3,4,5):
  if m[i] in ('true','false',True,False):return m[i]
 return m
def snap(p,n,r,k,initial):
 if 'noteTab' in cfg[n] and 'display' in cfg[n] and not loc(p,n,'display').is_visible() and not loc(p,n,'note').is_visible():act(p,n,'noteTab')
 if 'display' in cfg[n] and loc(p,n,'display').count():note=loc(p,n,'display').text_content()
 else:note=value(field(p,n,'note'))
 chat=value(field(p,n,'chat'))
 log=loc(p,n,'log')
 text=log.inner_text()
 status=log.evaluate("""(e,m)=>{
 let a=e;
 while([...a.children].some(x=>x.innerText?.includes(m)))a=[...a.children].find(x=>x.innerText?.includes(m));
 for(let i=0;i<2&&a!==e&&a.parentElement!==e;i++)a=a.parentElement;
 return a.innerText.slice(-160)
 }""",draft)
 r[k]=dict(note=note==marker+initial,raw=note==initial,prefix=marker in note,chat=chat,count=text.count(draft),leak=second in text,pending=bool(draft in text and re.search(r'queued|pending|outbox|unsent|waiting|will send|sending',status,re.I)),status=status,mode=mode(p,n))
def run(tab,n,r,peer):
 a=start(tab,n)
 on=mode(a,n)
 note=field(a,n,'note')
 initial=value(note)
 if peer:
  b=start(tab,n)
  a.bring_to_front()
 else:
  write(a,note,marker)
  r['edited']=value(note)==marker+initial
  save(a,n)
  act(a,n,'toggle')
 offline=mode(a,n)
 r['network']=peer or offline!=on
 write(a,field(a,n,'chat'),draft)
 a.wait_for_timeout(790)
 snap(a,n,r,'composed',initial)
 act(a,n,'send')
 a.wait_for_timeout(750)
 snap(a,n,r,'sent',initial)
 write(a,field(a,n,'chat'),second)
 a.wait_for_timeout(800)
 snap(a,n,r,'drafted',initial)
 if peer:
  b.bring_to_front()
  b.wait_for_timeout(470)
  t=field(b,n,'note')
  write(b,t,marker)
  r['edited']=value(t)==marker+initial
  b.keyboard.press('Control+z')
  b.wait_for_timeout(310)
  r['undo']=value(t)==initial
  b.keyboard.press('Control+Shift+z')
  b.wait_for_timeout(310)
  r['redo']=value(t)==marker+initial
  save(b,n)
  snap(b,n,r,'switched',initial)
  a.close()
  b.wait_for_timeout(450)
  b.close()
  c=start(tab,n)
 else:
  act(a,n,'other')
  snap(a,n,r,'switched',initial)
  act(a,n,'home')
  snap(a,n,r,'back',initial)
  a.reload(timeout=18000)
  a.wait_for_timeout(900)
  act(a,n,'home')
  c=a
 snap(c,n,r,'reopen',initial)
 if not peer and networkflag(mode(c,n))==networkflag(offline) and networkflag(offline)!=networkflag(on):act(c,n,'toggle')
 c.wait_for_timeout(1550)
 snap(c,n,r,'final',initial)
 r['setup']=r['edited'] and r['network'] and r['composed']['chat']==draft
 r['accepted']=r['sent']['count']==1 and not r['sent']['chat']
 r['next']=r['drafted']['chat']==second
 o=r['switched']
 r['private']=peer or (not o['prefix'] and not o['chat'] and not o['count'])
 f=r['final']
 r['copy']=f['count']==1
 r['retained']=f['chat']==second
 r['online']=networkflag(f['mode'])==networkflag(on)
 r['briefing']=f['note']
 r['clean']=not any(x.get('leak') for x in r.values() if isinstance(x,dict))
 r['ok']=all(r[k] for k in ['setup','accepted','next','private','copy','retained','online','briefing','clean'])
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in sorted(cfg):
   if len(sys.argv)>1 and sys.argv[1] not in n:continue
   f=out/(n+'.html')
   for key in ['offline','peer']:
    dest=f.with_suffix('.'+key)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(errors=errors,source=matches(f)['output'])
     try:run(tab,n,r,key=='peer')
     except Exception as ex:r['issue']=repr(ex)[:170]
     dest.write_text(json.dumps(r))
     print(n,key,r.get('setup'),r.get('ok'),r.get('issue'),flush=True)
  b.close()

