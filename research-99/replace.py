from overlap import *
def stale(tab,r):
 p=t.start(tab)
 q=t.start(tab)
 t.prepend(p,'msg',a)
 t.wait(p,920)
 t.msg(q).focus()
 t.msg(q).press('Control+a')
 q.keyboard.insert_text(b)
 t.wait(q,470)
 t.wait(q,920)
 assert b in json.dumps(t.saved(q))
 r['before']=[t.msg(x).input_value() for x in (p,q)]
 if r['before']==[a,b]:
  t.elem(p,'send').click()
  t.wait(p,850)
  r['visible']=snap(p)
  r['other']=snap(q)
  r['storedAfterSend']=b in json.dumps(t.saved(p))
 else:
  r['different']=True
 p.close()
 q.close()
 z=tab()
 t.go(z,0)
 r['saved']=t.saved(z)
 r['moon']=snap(z)
 r['pass']=r['moon'][1]==b and r['moon'][2:]==[1,0]
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge')
  for name in cfg:
   if sys.argv[1] not in name:continue
   t.cfg=cfg[name]
   f=item(name)
   verify(f)
   dest=work/'outputs'/(name+'.replace')
   if dest.exists():continue
   with application(browser,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:stale(tab,r)
    except Exception as e:r['issue']=repr(e)[:160]
    dest.write_text(json.dumps(r))
    print(name,r.get('before'),r.get('moon'),r.get('pass'),r.get('issue'),flush=True)
  browser.close()
