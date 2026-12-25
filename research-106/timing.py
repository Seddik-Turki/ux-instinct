from overlap import *
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for model in sys.argv[1:]:
  name='cue-'+model+'-recoverable'
  t.cfg=cfg[name]
  f=item(name)
  verify(f)
  for i,delay in enumerate([0,125,250,0,125,250]):
   dest=work/'outputs'/(name+'.timing'+str(i))
   if dest.exists():continue
   with application(browser,f,1280) as (tab,errors):
    p=t.start(tab)
    q=t.start(tab)
    t.prepend(p,'msg',a)
    t.wait(p,580)
    t.msg(q).focus()
    t.msg(q).press('Control+a')
    q.keyboard.insert_text(b)
    t.wait(q,1000)
    r=dict(delay=delay,errors=errors,before=[t.msg(z).input_value() for z in (p,q)])
    p.evaluate("""()=>{window.sequence99=[];for(let k of ['pointerdown','pointerup','click','message'])addEventListener(k,e=>sequence99.push([Math.round(performance.now()),k,k==='message'?e.data?.type:e.target.closest('button')?.innerText]),true)}""")
    if r['before']==[a,b]:t.elem(p,'send').click(delay=delay)
    t.wait(p,920)
    r['visible']=snap(p)
    r['events']=p.evaluate("sequence99")
    p.close()
    q.close()
    z=tab()
    t.go(z,0)
    r['moon']=snap(z)
    r['saved']=t.saved(z)
    r['pass']=r['moon'][1]==b and r['moon'][2:]==[1,0]
    dest.write_text(json.dumps(r))
    print(name,delay,r['moon'][1:],flush=True)
 browser.close()
