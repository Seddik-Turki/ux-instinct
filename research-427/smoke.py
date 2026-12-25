from probe import *
def smoke(b,file,key):
 with application(b,file,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(710)
  r=dict(errors=errors,hash=sha(file.read_bytes()),fields=readall(p,n),ids=p.evaluate("""()=>['label','essay'].map(k=>Array.from(document.querySelectorAll('#'+k),e=>e.tagName))"""))
  def snap(k):
   p.wait_for_timeout(480)
   r[k]=dict(sha=sha(p.screenshot(path=diag/(key+'.'+k+'.jpg'),quality=76)),values=readall(p,n),copies=locate(p,n,'log').inner_text().count('Orbit 68'))
  snap('start')
  for k,t in zip(fields,['Note 61. ','Line 63. ','Orbit 68']):insert(p,n,k,t)
  snap('typed')
  r['sendDisabled']=locate(p,n,'send').is_disabled()
  try:click(p,n,'send')
  except Exception as e:r['sendIssue']=str(e)[:110]
  snap('send');p.reload(timeout=15000);p.wait_for_timeout(630);show(p,n,'chat');snap('reload')
  (diag/(key+'.json')).write_text(json.dumps(r))
  print(key,r['ids'],len(errors),[len(t) for t in r['fields']],r['reload']['copies'],flush=True)

diag=root/'smoke'/'opened';diag.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for n in sys.argv[1:] or cfg:
  if (diag/(n+'.json')).exists():continue
  f=out/(n+'.html')
  matches(f);smoke(b,f,n)


