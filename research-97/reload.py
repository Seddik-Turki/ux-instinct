from suite import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name,pair in files.items():
  if sys.argv[1] not in name:continue
  t.cfg=cfg[name]
  for index,f in [(1,pair[1])]:
   t.elem=elem if index else original
   for k in ['msg','note']:
    dest=here/'outputs'/(f.stem+'.reload'+k)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     p=t.start(tab)
     r=dict(errors=errors,tests=[])
     for i in range(3):
      x=t.elem(p,k)
      x.focus()
      x.press('Control+Home')
      marker='Reopen'+str(i)+' '
      initial=x.input_value()
      p.keyboard.insert_text(marker)
      p.reload(wait_until='domcontentloaded')
      t.wait(p,630)
      r['tests'].append(t.elem(p,k).input_value()==marker+initial)
     print(f.stem,k,r,flush=True)
     dest.write_text(json.dumps(r))
 b.close()
