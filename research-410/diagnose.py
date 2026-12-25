import probe,compose,reconnect,restart
from probe import *
n='show1-astra-nudge'
diag=root/'diagnostic';diag.mkdir(exist_ok=True)
f=out/(n+'.html')
meta=matches(f)
s=get(f)
for k in ['label','essay']:
 for tag in ['<symbol id="','<use href="#']:
  token=tag+k+'"'
  assert s.count(token)==1
  s=s.replace(token,tag+'icon-'+k+'"')
g=diag/f.name
g.write_text(s,encoding='utf8')
g.with_suffix('.json').write_text(json.dumps(dict(meta,diagnostic=True,parentHash=meta['output'],output=sha(g.read_bytes()))))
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
  try:click(p,n,'send')
  except Exception as e:r['sendIssue']=str(e)[:110]
  snap('send');p.reload(timeout=15000);p.wait_for_timeout(630);snap('reload')
  (diag/(key+'.json')).write_text(json.dumps(r))
  print(key,r['ids'],len(errors),[len(t) for t in r['fields']],r['reload']['copies'],flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for key,file in [('original',f),('renamed',g)]:
   if not (diag/(key+'.json')).exists():smoke(b,file,key)
  probe.out=diag;probe.dest=diag
  for m in ['cross','undo','essay']:runone(b,n,m)
