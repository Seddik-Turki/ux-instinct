from trials import *
labels=['Draft in first tab','Open second tab','Update fabrication','Send in second tab','Reopen after closing first tab']
keys=['first','second','update','sent','reopen']
msg='Use a matte finish.'
def background(b,n):
 path=data/(n+'.sync.json')
 if path.exists():return
 f=out/(n+'.html')
 with application(b,f,1280) as (tab,errors):
  r={'source':matches(f)['output'],'errors':errors,'app':n}
  def snap(t,k):
   show(t,n,'chat');t.wait_for_timeout(350)
   r[k]={'values':readall(t,n),'sent':locate(t,n,'log').inner_text().count(msg),'sha':sha(t.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=76))}
   return r[k]['values']
  try:
   p=tab();p.wait_for_timeout(600)
   for k,t in zip(fields,['Bronze finish. ','Trial 36. ',msg]):insert(p,n,k,t)
   p.wait_for_timeout(780);initial=snap(p,'first')
   p.evaluate("""()=>{window.__seen=[];document.addEventListener('visibilitychange',e=>window.__seen.push([document.visibilityState,e.isTrusted]))}""")
   q=tab();q.wait_for_timeout(850);second=snap(q,'second')
   r['shared']=second==initial
   insert(q,n,'script','Trial 37. ')
   if cfg[n].get('single'):q.locator('#saveNote').click()
   show(q,n,'chat').click()
   if not val(locate(q,n,'chat')):insert(q,n,'chat',msg)
   upd=snap(q,'update')
   assert upd[2]==msg,upd[2]
   click(q,n,'send');after=snap(q,'sent')
   r['events']=p.evaluate('window.__seen')
   r['hidden']=p.evaluate('document.hidden && !document.hasFocus()') and r['events']==[['hidden',True]]
   p.close(run_before_unload=False);q.wait_for_timeout(420)
   third=tab();third.wait_for_timeout(800);last=snap(third,'reopen')
   r['local']=r['sent']['sent']==1 and not after[2]
   r['retired']=r['reopen']['sent']==1 and not last[2]
   r['notes']=last[:2]==[initial[0],'Trial 37. '+initial[1]]
   r['edited']=upd[1]=='Trial 37. '+second[1]
  except Exception as e:r['issue']=str(e)[:230]
  path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
  print(n,r.get('issue') or [r[k] for k in ['hidden','shared','local','retired','edited','notes']],errors,flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:background(b,n)

