from workflow import *
def trial(tab,n,r,path):
 p=tab();p.wait_for_timeout(590)
 t=field(p,n,'chat')
 write(p,t,'Violet 635')
 button=locator(p,cfg[n].get('send',cfg[n].get('sendButton','button#send')))
 r['enabled']=button.is_enabled()
 if path=='button':
  if not r['enabled']:
   r['sent']=False
   return
  button.click()
 else:p.keyboard.press('Enter')
 p.wait_for_timeout(620)
 r['sent']=loc(p,n,'log').inner_text().count('Violet 635')==1 and not value(field(p,n,'chat')).strip()
 r['value']=value(field(p,n,'chat'))
 r['count']=loc(p,n,'log').inner_text().count('Violet 635')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in cfg:
  if len(sys.argv)>1 and not any(x in n for x in sys.argv[1:]):continue
  f=out/(n+'.html')
  for path in ['button','enter']:
   dest=f.with_suffix('.'+path)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:trial(tab,n,r,path)
    except Exception as e:r['issue']=str(e)[:140]
    dest.write_text(json.dumps(r))
    print(n,path,r.get('sent'),r.get('issue'),flush=True)
 b.close()
