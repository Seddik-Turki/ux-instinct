from common import *
d=root/'layout';d.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for source in [root.parent/'research-408',root]:
  for f in sorted((source/'outputs').glob('*.html')):
   if source==root and f.stem.endswith('control'):continue
   if not f.with_suffix('.json').exists():continue
   name=source.name[-3:]+'-'+f.stem
   path=d/(name+'.json')
   if path.exists():continue
   r=dict(source=matches(f)['output'],results=[])
   with application(b,f,1280) as (tab,errors):
    p=tab()
    for w in [1280,720,390,320]:
     p.set_viewport_size(dict(width=w,height=860))
     p.wait_for_timeout(580);p.evaluate("document.fonts.ready")
     a=p.evaluate(get(root/'overlap.js'))
     a['sha']=sha(p.screenshot(path=d/(name+'.'+str(w)+'.jpg'),quality=79))
     r['results'].append(a)
    r['errors']=errors
   print(name,[(a['width'],len(a['issues']),len(a['clipped']),a['overflow']) for a in r['results'] if a['issues'] or a['clipped'] or a['overflow']],errors,flush=True)
   path.write_text(json.dumps(r))
