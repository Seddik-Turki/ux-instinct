from check import *
folder=root/'tab_order';folder.mkdir(exist_ok=True)
with browser() as b:
 for n in sys.argv[1:] or cfg:
  f=out/(n+'.html');path=folder/(n+'.json')
  if path.exists():continue
  r=dict(source=matches(f)['output'],stops=[])
  with application(b,f,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(890);p.set_default_timeout(4600)
   for i in range(30):
    p.keyboard.press('Tab');p.wait_for_timeout(95)
    item=p.evaluate("""()=>{const e=document.activeElement; return [e.tagName,e.id,e.type,e.getAttribute('role'),e.getAttribute('aria-label')||e.title||e.innerText?.slice(0,28),e.className?.baseVal||String(e.className)]}""")
    if item in r['stops'] and item[0]=='BODY':break
    r['stops'].append(item)
    if item[0]=='IFRAME':break
    if not (re.search(r'left|door-handle|barn door|door angle',str(item),re.I) and (item[0]=='BUTTON' or item[2]=='range' or item[3]=='slider')):continue
    k=str(i);d=r[k]=dict(start=angles(p,n),item=item)
    for name,key in [('next','ArrowRight'),('back','ArrowLeft')]:
     p.keyboard.press(key);p.wait_for_timeout(460);d[name]=angles(p,n)
     d[name+'Image']=sha(p.screenshot(path=path.with_suffix('.'+k+'.'+name+'.jpg'),quality=76))
    if d['next']!=d['start']:break
   r['errors']=errors
  path.write_text(json.dumps(r))
  print(n,len(r['stops']),[(v['item'][:3],v['start'],v['next'],v['back']) for v in r.values() if type(v)==dict],flush=True)
