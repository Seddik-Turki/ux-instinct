from compare import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in list(cfg):
  if len(sys.argv)>1 and n!=sys.argv[1]:continue
  p=b.new_page()
  err=[]
  p.on('pageerror',lambda e:err.append(str(e)[:150]))
  p.route('**/*',lambda r:r.fulfill(body='<html></html>',content_type='text/html'))
  p.goto("http://127.0.0.1/")
  p.set_content('<iframe sandbox="allow-scripts" style="width:1220px;height:680px"></iframe>')
  p.locator('iframe').evaluate('(e,s)=>e.srcdoc=s',app(out/(n+'.html')).replace('__SAVED__','[]'))
  p.wait_for_timeout(980)
  f=p.locator('iframe').element_handle().content_frame()
  print(n,err,[(len(z.locator('textarea').all()),z.url[:16]) for z in p.frames])
  if not err:
   act(f,n,'home')
   for k in ['note','chat']:
    t=field(f,n,k)
    write(p,t,'Lime 618 ')
    assert value(t).startswith('Lime 618 ')
   print('verified',err)
  p.close()
 b.close()
