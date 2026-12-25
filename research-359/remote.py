from workflow import *
def probe(tab,n,r):
 p=tab();p.wait_for_timeout(750)
 def ids(z):
  return z.evaluate("""()=>{const ids={};for(let e of document.querySelectorAll('[id]'))(ids[e.id]??=[]).push(e.tagName);return Object.entries(ids).filter(([k,v])=>v.length>1)}""")
 r['duplicates']=[ids(z) for z in p.frames]
 def current(p):
  return value(field(p,n,'chat'))
 def logs(p):
  return loc(p,n,'log').inner_text().count('Cedar 421')
 def snap(k,p):
  t=field(p,n,'chat')
  r[k]=dict(chat=value(t),copies=logs(p))
  p.screenshot(path=out/(n+'.'+k+'.jpg'),quality=79)
 write(p,field(p,n,'chat'),'Cedar 421')
 p.wait_for_timeout(920)
 q=tab();q.wait_for_timeout(830)
 snap('linked',q)
 r['shared']=current(q)=='Cedar 421'
 if r['shared']:
  if 'send' in cfg[n]:act(q,n,'send')
  else:field(q,n,'chat').press('Enter')
  q.wait_for_timeout(960)
 snap('remoteSent',q)
 r['sent']=r['shared'] and logs(q)==1 and current(q)==''
 p.bring_to_front();p.wait_for_timeout(580)
 snap('origin',p)
 r['sync']=r['sent'] and logs(p)==1 and current(p)==''
 t=field(p,n,'chat')
 t.click()
 p.keyboard.press('Control+z')
 p.wait_for_timeout(520)
 snap('originUndo',p)
 r['safe']=r['sync'] and current(p)=='' and logs(p)==1
 p.close();q.close()
 z=tab();z.wait_for_timeout(660)
 snap('returned',z)
 r['reopen']=r['safe'] and logs(z)==1 and current(z)==''
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n,c in cfg.items():
   f=out/(n+'.html')
   dest=f.with_suffix('.remote')
   if dest.exists() or (len(sys.argv)>1 and not any(x in n for x in sys.argv[1:])):continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:probe(tab,n,r)
    except Exception as e:r['issue']=str(e)[:180] or type(e).__name__
    dest.write_text(json.dumps(r))
    print(n,{k:v for k,v in r.items() if type(v)==bool or k in ['issue','errors','duplicates']},flush=True)
  b.close()
