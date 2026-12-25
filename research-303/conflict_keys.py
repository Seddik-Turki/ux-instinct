from choices import *
exec(get(root/'scout.py').split('def scout')[0].split('from common import *')[1])
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  for k in ['note','chat']:
   src=folder/(name+'.'+k+'.json')
   d=read(src)
   s=read(src.with_suffix('.choice'))
   if not s['ok']:continue
   target=s['steps'][0]['target']
   for w in [320,390,1280]:
    f=out/(name+'.html')
    with application(b,f,w) as (tab,errors):
     p=tab()
     p.add_init_script("(()=>{if(window!==top)return;localStorage.clear();for(const [key,v] of "+json.dumps(d['pairs'])+")localStorage.setItem(key,v)})()")
     p.reload(timeout=17000)
     p.wait_for_timeout(850)
     p.set_default_timeout(4500)
     act(p,name,'home')
     t=field(p,name,k)
     fr=t.element_handle().owner_frame()
     t.scroll_into_view_if_needed()
     r=dict(name=name,source=d['source'],field=k,width=w,errors=errors,**fr.evaluate(check))
     r['start']=value(t)==s['start']
     if s['steps'][0]['method']=='select':
      a=fr.locator('select:visible').first
      assert a.evaluate('e=>e.options.length')==2
      key='ArrowUp' if a.evaluate('e=>e.selectedIndex')==1 else 'ArrowDown'
     else:
      a=fr.locator(','.join(x.format(target.strip()) for x in ['button:visible[title*="{}"]','button:visible[aria-label*="{}"]','button:visible:has-text("{}")'])).first
      key='Enter'
     r['key']=key
     r['tabIndex']=a.evaluate('e=>e.tabIndex')
     a.focus()
     r['focused']=a.evaluate('e=>document.hasFocus()&&document.activeElement===e')
     p.keyboard.press(key)
     p.wait_for_timeout(560)
     r['exact']=value(field(p,name,k))==target+d['initial']
     rows.append(r)
     Path('keys.json').write_text(json.dumps(rows,indent=2))
     if not r['exact'] or r['overflow'] or errors or r['hits']:print(r,flush=True)
 b.close()
print(len(rows),sum(x['exact'] for x in rows))

