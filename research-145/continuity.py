from exercise import *
def run_case(tab,name,r,offline):
 p=tab()
 p.set_default_timeout(5200)
 p.wait_for_timeout(600)
 interact(p,'home',name)
 if offline:interact(p,'toggle',name)
 def composer():return fields(p,name)[1]
 def log():return getloc(p,'log',name).inner_text()
 write(p,composer(),draft)
 getloc(p,'send',name).click()
 p.wait_for_timeout(400)
 r['afterClick']=composer().input_value()
 r['focus']=composer().evaluate('e=>document.activeElement===e&&document.hasFocus()')
 nextText='Iris 174'
 p.keyboard.type(nextText,delay=55)
 p.wait_for_timeout(680)
 r['afterKeys']=composer().input_value()
 if offline:interact(p,'toggle',name)
 p.wait_for_timeout(1300)
 r['count']=log().count(draft)
 r['leak']=nextText in log()
 r['final']=composer().input_value()
 r['pass']=r['count']==1 and not r['leak'] and r['afterClick']=='' and r['afterKeys']==r['final']==nextText
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError') or (len(sys.argv)>1 and sys.argv[1] not in name):continue
  f=out/(name+'.html')
  matches(f)
  dest=f.with_suffix('.continuity')
  if dest.exists():continue
  rows={}
  for key in ['online','offline']:
   with application(b,f,1280) as (tab,errors):
    r=rows[key]=dict(errors=errors)
    try:run_case(tab,name,r,key=='offline')
    except Exception as e:r['issue']=repr(e)[:165]
  rows['both']=all(rows[k].get('pass') for k in ['online','offline'])
  dest.write_text(json.dumps(rows))
  print(name,[(k,rows[k].get('focus'),rows[k].get('pass'),rows[k].get('issue')) for k in ['online','offline']],flush=True)
 b.close()
