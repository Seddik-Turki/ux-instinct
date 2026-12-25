from probe import *
msg='Check the swivel.'
newer='Try the lighter shade.'
def trial(b,n,mode):
 f=out/(n+'.html');path=dest/(n+'.'+mode+'.json')
 if path.exists():return
 r=dict(source=matches(f)['output'])
 with application(b,f,1280) as (tab,errors):
  def snap(t,k):
   if k!='blur':show(t,n,'chat')
   t.wait_for_timeout(180)
   log=locate(t,n,'log').inner_text()
   r[k]=dict(draft=val(locate(t,n,'chat')),sent=log.count(msg),other=log.count(newer),enabled=locate(t,n,'send').is_enabled(),sha=sha(t.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=80)))
  def submit(t):
   send=show(t,n,'send')
   if not send.is_enabled():return ''
   el=locate(t,n,'chat')
   # Capture the actual input at the beginning of click dispatch.
   same=send.evaluate('(e,field)=>e.ownerDocument===field.ownerDocument',el.element_handle()) if type(cfg[n]['chat'])==type(cfg[n]['send']) else False
   if same:send.evaluate("""(e,t)=>e.addEventListener('click',()=>window.__probeText=t.value??t.innerText,{capture:true,once:true})""",el.element_handle())
   before=val(el)
   click(t,n,'send')
   return locate(t,n,'chat').evaluate('()=>window.__probeText') if same else before
  try:
   p=tab();insert(p,n,'chat',msg);p.wait_for_timeout(950);q=tab()
   snap(q,'second')
   r['shared']=r['second']['draft']==msg
   if not r['shared']:insert(q,n,'chat',msg)
   if mode=='retry':
    r['clicked']=submit(q);snap(q,'sent')
    p.bring_to_front();p.wait_for_timeout(1800);snap(p,'back')
    show(p,n,'intro').click();p.wait_for_timeout(350);snap(p,'blur')
    r['retried']=bool(r['blur']['enabled'] and r['blur']['draft']==msg)
    if r['retried']:submit(p)
    q.close();p.reload();p.wait_for_timeout(500);snap(p,'reload')
    field=show(p,n,'chat');field.click();field.press('Control+a');p.keyboard.insert_text(msg)
    p.wait_for_timeout(600);r['intentional']=submit(p);p.reload();p.wait_for_timeout(550);snap(p,'repeat')
   else:
    locate(q,n,'chat').click()
    field=show(p,n,'chat');field.click();field.press('Control+a');p.keyboard.insert_text(newer)
    p.wait_for_timeout(650);snap(p,'changed')
    q.bring_to_front();snap(q,'preview')
    r['clicked']=submit(q) if r['preview']['draft']==msg else ''
    snap(q,'after')
    p.bring_to_front();p.wait_for_timeout(750);snap(p,'back')
    q.close();p.reload();p.wait_for_timeout(600);snap(p,'reload')
  except Exception as e:r['issue']=str(e)[:240]
  r['errors']=errors
  path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
  print(n,mode,r.get('issue') or [r['shared'],r['clicked'],r['reload']['draft'],r['reload']['sent'],r.get('repeat',{}).get('sent')],errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in sys.argv[1:] or cfg:
   for m in ['retry','newer']:trial(b,n,m)
  b.close()
