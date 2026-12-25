from choices import *
from preview import preview
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  if not (folder/(name+'.note.choice')).exists():continue
  for k in ['note','chat']:
   d=read(folder/(name+'.'+k+'.json'))
   s=read(folder/(name+'.'+k+'.choice'))
   src=preview(f).replace('__SAVED__',json.dumps(d['pairs']).replace('<',r'\u003c'))
   p=b.new_page(viewport=dict(width=1280,height=860))
   p.set_default_timeout(5800)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)[:115]))
   p.route('**/*',lambda r:r.fulfill(content_type='text/html',body='<html></html>'))
   p.goto('http://127.0.0.1/')
   p.set_content('<iframe style="width:100%;height:800px" sandbox="allow-scripts allow-forms"></iframe>')
   p.locator('iframe').evaluate('(e,s)=>e.srcdoc=s',src)
   p.wait_for_timeout(1100)
   z=p.locator('iframe').first.element_handle().content_frame()
   r={}
   try:
    act(z,name,'home')
    recover(z,name,k,r)
    print(name,k,errors,r['before']==s['before'],r['method'],s['method'],r.get('selected')==s.get('selected'),flush=True)
   except Exception as ex:print(name,k,errors,repr(ex)[:140],flush=True)
   p.close()
 b.close()
