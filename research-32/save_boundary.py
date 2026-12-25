from decisions import *
def check(tab,delay):
 p=tab()
 doc(p,0)
 last=paras(p).last
 old=last.inner_text()
 prefix='red clay, then '
 last.focus()
 last.press('Control+Home')
 p.keyboard.insert_text(prefix)
 p.wait_for_timeout(delay)
 card=p.locator('#cards .card').filter(has_text=re.compile('terracotta',re.I)).first
 status=p.locator('#status').inner_text()
 card.get_by_role('button',name=re.compile('accept',re.I)).click()
 p.wait_for_timeout(670)
 expected=prefix+re.sub('red clay','terracotta',old,count=1,flags=re.I)
 def read():
  return {'text':last.inner_text()==expected,'closed':'terracotta' not in p.inner_text('#cards').lower(),'other':'ochre' in p.inner_text('#cards').lower(),'prefix':last.inner_text().startswith(prefix)}
 before=read()
 p.reload()
 doc(p,0)
 return dict(status=status,visible=before,reopened=read())
if __name__=='__main__':
 results={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for d in (root,root.parent/'research-31'):
   f=d/'pilot/folio-sol-skill.html'
   results[d.name]={}
   for delay in (10,850):
    for w in [390,1280]:
     with application(b,f,w) as (tab,errors):
      r=check(tab,delay)
      r['errors']=errors
      results[d.name][str(w)+'-'+str(delay)]=r
      print(d.name,w,delay,r,flush=True)
  b.close()
 (root/'boundary.json').write_text(json.dumps(results,indent=2))
