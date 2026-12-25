from compare import *
def text(p):return field(p).input_value().strip()
def switch(p,f):
 if p.locator(selectors[f.stem]['conflict']).evaluate('e=>e.tagName')=='SELECT':
  picker=p.locator(selectors[f.stem]['conflict'])
  picker.select_option(index=1-picker.evaluate('x=>x.selectedIndex'))
 else:
  p.locator(selectors[f.stem]['conflict']).click()
 p.wait_for_timeout(320)
def check(b,m,w):
 f,_=source('radio',m,'durable')
 cfg=selectors[f.stem]
 key=f.stem
 r=read(out/(key+'-confirm-verified.json'))
 x={}
 with application(b,f,w) as (tab,errors):
  p=tab()
  x['clean']=not p.locator(cfg['conflict']).is_visible()
  p.add_init_script(script="if(location.origin==='https://trial.invalid'){localStorage.clear();for(const [k,v] of "+json.dumps(r['saved'])+") localStorage.setItem(k,v)}")
  p.reload()
  p.wait_for_timeout(550)
  pick(p,f,0)
  log=p.locator(cfg['log'])
  x['unsent']=not any(t in log.inner_text() for t in ['港','Cobalt 481','みなと'])
  x['initial']=text(p)
  x['picker']=p.locator(cfg['conflict']).is_visible()
  x['overflow']=p.evaluate('document.documentElement.scrollWidth>innerWidth')
  p.screenshot(path=out/(key+f'.conflict{w}.jpg'),quality=80)
  if x['picker']:
   switch(p,f)
   x['other']=text(p)
   x['both']={x['initial'],x['other']}=={'港','Cobalt 481'}
   switch(p,f)
   x['roundtrip']=text(p)==x['initial']
   p.locator(cfg['send']).first.click()
   p.wait_for_timeout(770)
   x['postSend']=text(p)
   p.close()
   q=tab()
   pick(q,f,0)
   x['remaining']=text(q)
   s=q.locator(cfg['log']).inner_text()
   x['onlyOne']=s.count(x['initial'])==1 and x['other'] not in s
   x['keptOther']=x['remaining']==x['other']
   x['afterSend']=q.evaluate('Object.entries(localStorage)')
   x['hiddenAgain']=not q.locator(cfg['conflict']).is_visible()
  x['errors']=errors
  print(key,w,{k:v for k,v in x.items() if k!='afterSend'},flush=True)
  (out/(key+f'.access{w}')).write_text(json.dumps(x))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for m in sys.argv[1:]:
  for w in [390,1280]:check(b,m,w)
 b.close()


