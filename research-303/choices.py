from workflow import *
folder=root/'conflicts'
labels=('Hazel 527 ','Birch 416 ')
def recover(p,name,k,r):
 target=r['target']
 box=field(p,name,k)
 r['before']=value(box)
 spec=cfg[name]
 frame=spec[k].split('|')[0]+'|' if spec[k].startswith('frame:') else ''
 find=lambda css:locator(p,spec[k+'Select'] if css=='select:visible' and k+'Select' in spec else frame+css)
 custom=spec.get(k+'Choice')
 if custom:
  for sel in custom if isinstance(custom,list) else [custom]:
   locator(p,sel.replace('{target}',target.strip())).click()
   p.wait_for_timeout(400)
  r['method']='button'
 elif find('select:visible').count() and find('select:visible').locator('option').filter(has_text=target.strip()).count():
  t=find('select:visible')
  option=t.locator('option').filter(has_text=target.strip()).first
  t.select_option(value=option.get_attribute('value'))
  r['method']='select'
 else:
  for css in ['button:visible[title*="{}"]','button:visible[aria-label*="{}"]','button:visible:has-text("{}")','label:visible:has-text("{}")']:
   t=find(css.format(target.strip()))
   if t.count():
    t.click()
    r['method']=css.split(':visible')[0]
    break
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
 before=value(field(p,name,k))
 initial=d['initial']
 a,b=labels
 if before==a+initial:a,b=b,a
 r.update(start=before,steps=[],chosen=False,ok=False)
 for target in ([a,b] if k=='note' else [a]):
  step=dict(target=target)
  r['steps'].append(step)
  recover(p,name,k,step)
  expected=target+initial
  step['chosen']=step.get('selected')==expected and step['before']!=expected and step['method']!='no choice'
  if not step['chosen']:return
  r['chosen']=True
  if k=='note':
   step['saveEnabled']='save' in cfg[name] and loc(p,name,'save').is_visible() and loc(p,name,'save').is_enabled()
   save(p,name)
  else:act(p,name,'send')
  p.wait_for_timeout(950)
  p.close()
  p=start(tab,name)
  if k=='note':
   step['reopen']=value(field(p,name,k))
   step['exact']=step['reopen']==expected
  else:
   field(p,name,k)
   log=loc(p,name,'log').inner_text()
   step['copies']=log.count(target.strip())
   step['wrong']=b.strip() in log
   step['exact']=step['copies']==1 and not step['wrong']
  if not step['exact']:return
 r['ok']=before==b+initial and all(d['stored'])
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
     print(name,k,len(r.get('steps',[])),r.get('chosen'),r.get('ok'),r.get('issue'),flush=True)
  b.close()
