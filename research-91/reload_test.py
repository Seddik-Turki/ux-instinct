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
 b.reload()
 b.wait_for_timeout(450)
 r['sameTab']=field(b).input_value()
 r['pickerBeforeClose']=b.locator(selectors[f.stem]['conflict']).is_visible()
 b.close()
 a.close()
 q=tab()
 r['saved']=snapshot(q)
 r['pickerAfterClose']=q.locator(selectors[f.stem]['conflict']).is_visible()
 pick(q,f,0)
 r['visible']=field(q).input_value()
 r['screen']=q.locator('body').inner_text()[:1300]
 r['peerLive']='Cobalt 481' in r['visible']
 r['mineLive']='港' in r['visible']
 r['peerStored']=any('Cobalt 481' in v for k,v in r['saved'])
 r['mineStored']=any('港' in v for k,v in r['saved'])
 r['noPreview']=not any('みなと' in v for k,v in r['saved'])
 return r

with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for m in ['sol','astra']:
  f,_=source('radio',m,'recovery')
  with application(b,f,1280) as (tab,errors):
   r=run(tab,f,True)
   print(m,r['pickerBeforeClose'],r['pickerAfterClose'],errors,flush=True)
   f.with_suffix('.reload').write_text(json.dumps(r))
 b.close()
