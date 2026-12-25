from workflow import *
folder=root/'conflicts'
target='Hazel 527 '
first='Birch 416 '
def recover(p,name,k,r):
 box=field(p,name,k)
 r['before']=value(box)
 spec=cfg[name]
 frame=spec[k].split('|')[0]+'|' if spec[k].startswith('frame:') else ''
 find=lambda css:locator(p,spec[k+'Select'] if css=='select:visible' and k+'Select' in spec else frame+css)
 custom=spec.get(k+'Choice')
 if custom:
  for sel in custom if isinstance(custom,list) else [custom]:
   locator(p,sel).click()
   p.wait_for_timeout(400)
  r['method']='button'
 elif find('select:visible').count() and find('select:visible').locator('option').filter(has_text=target.strip()).count():
  t=find('select:visible')
  option=t.locator('option').filter(has_text=target.strip()).first
  t.select_option(value=option.get_attribute('value'))
  r['method']='select'
 elif find('button:visible[title*="Hazel 527"]').count():
  find('button:visible[title*="Hazel 527"]').click()
  r['method']='titled button'
 elif find('button:visible:has-text("Hazel 527")').count():
  find('button:visible:has-text("Hazel 527")').click()
  r['method']='named button'
 else:
  r['method']='no choice'
  return
 p.wait_for_timeout(480)
 if k+'Keep' in spec:
  act(p,name,k+'Keep')
 r['selected']=value(field(p,name,k))
def test(tab,name,k,d,r):
 p=tab()
 p.add_init_script("(()=>{if(window!==top)return;localStorage.clear();for(const [key,v] of "+json.dumps(d['pairs'])+")localStorage.setItem(key,v)})()")
 p.reload(timeout=17000)
 p.wait_for_timeout(860)
 p.set_default_timeout(5100)
 act(p,name,'home')
 recover(p,name,k,r)
 expected=target+d['initial']
 r['default']=r['before']==expected
 r['chosen']=r.get('selected')==expected and r['method']!='no choice'
 if not r['chosen']:
  r['ok']=False
  return
 if k=='note':save(p,name)
 else:act(p,name,'send')
 p.wait_for_timeout(950)
 p.close()
 z=start(tab,name)
 if k=='note':
  r['reopen']=value(field(z,name,k))
  r['ok']=r['reopen']==expected
 else:
  field(z,name,k)
  log=loc(z,name,'log').inner_text()
  r['copies']=log.count(target.strip())
  r['wrong']=first.strip() in log
  r['ok']=r['copies']==1 and not r['wrong']
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for name in sorted(cfg):
   if len(sys.argv)>1 and sys.argv[1] not in name:continue
   f=out/(name+'.html')
   for k in ['chat','note']:
    src=folder/(name+'.'+k+'.json')
    dest=src.with_suffix('.choice')
    if not src.exists() or dest.exists():continue
    d=read(src)
    if d.get('issue') or not d.get('setup'):continue
    assert d['source']==matches(f)['output']
    with application(b,f,1280) as (tab,errors):
     r=dict(source=d['source'],seed=sha(src.read_bytes()),errors=errors)
     try:test(tab,name,k,d,r)
     except Exception as e:r['issue']=repr(e)[:200]
     dest.write_text(json.dumps(r))
     print(name,k,r.get('method'),r.get('chosen'),r.get('ok'),r.get('issue'),flush=True)
  b.close()
