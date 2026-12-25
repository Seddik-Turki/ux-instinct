from compare import *
def snapshot(p):return p.evaluate('Object.entries(localStorage)')
def state(p):
 return p.evaluate("""()=>({text:document.querySelector('textarea:not([hidden])')?.value,events:window.trace})""")
def run(tab,f,confirm):
 a,b=tab(),tab()
 for p in (a,b):
  pick(p,f,0)
  x=field(p)
  x.focus()
  x.evaluate("""e=>{e.setSelectionRange(0,0);window.trace=[];for(const n of ['compositionstart','compositionend','input','blur'])e.addEventListener(n,v=>trace.push([n,v.isTrusted,!!v.isComposing,e.value.slice(0,15)]))}""")
 base=field(b).input_value()
 assert field(a).input_value()==base
 c=b.context.new_cdp_session(b)
 for t in ['み','みな','みなと']:
  c.send('Input.imeSetComposition',dict(text=t,selectionStart=len(t),selectionEnd=len(t)))
 b.wait_for_timeout(150)
 r=dict(before=state(b),base=base)
 assert field(b).input_value()=='みなと'+base
 field(a).fill('Cobalt 481 '+base)
 a.wait_for_timeout(1450)
 r.update(peer=state(a),pending=state(b),during=snapshot(a))
 r['preeditKept']=field(b).input_value()=='みなと'+base and not any(e[0]=='compositionend' for e in r['pending']['events'])
 r['preeditPrivate']=not any('みなと' in v for k,v in r['during']) and 'みなと' not in field(a).input_value()
 if confirm:c.send('Input.insertText',dict(text='港'))
 else:c.send('Input.imeSetComposition',dict(text='',selectionStart=0,selectionEnd=0))
 b.wait_for_timeout(1450)
 r.update(after=state(b),other=state(a),written=snapshot(b),notice=b.locator('body').inner_text()[:1200])
 b.close()
 a.close()
 q=tab()
 r['saved']=snapshot(q)
 pick(q,f,0)
 r['visible']=field(q).input_value()
 r['screen']=q.locator('body').inner_text()[:1300]
 r['peerLive']='Cobalt 481' in r['visible']
 r['mineLive']='港' in r['visible']
 r['peerStored']=any('Cobalt 481' in v for k,v in r['saved'])
 r['mineStored']=any('港' in v for k,v in r['saved'])
 r['noPreview']=not any('みなと' in v for k,v in r['saved'])
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge')
  import time
  for m in ['sol','astra']:
   deadline=time.monotonic()+410
   while not (out/f'radio-{m}-durable.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(2)
   while 'radio-'+m+'-durable' not in read(root/'selectors.json'):time.sleep(2)
   selectors.update(read(root/'selectors.json'))
   for mode in ['confirm','cancel']:
    for app in ['radio']:
     for arm in ['durable']:
      f,meta=source(app,m,arm)
      assert f.stem==f'{app}-{m}-{arm}'
      name=f'{app}-{m}-{arm}-{mode}-verified'
      dest=out/(name+'.json')
      if dest.exists():continue
      with application(browser,f,1280) as (tab,errors):
       try:r=run(tab,f,mode=='confirm')
       except Exception as e:
        print(name,'ERROR',repr(e)[:140],flush=True)
        continue
       r.update(model=meta['model'],app=app,arm=arm,mode=mode,errors=errors,sha=meta['output'])
       dest.write_text(json.dumps(r,indent=2))
       print(name,[k for k,v in r.items() if v is True],errors,flush=True)
  browser.close()



