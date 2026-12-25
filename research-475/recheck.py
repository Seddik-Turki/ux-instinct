from common import *
folder=root/'rechecked';folder.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for path in (root/'survey').glob('*.json'):
  f=out/(path.stem+'.html')
  for width,row in read(path).items():
   dest=folder/(path.stem+'.'+width+'.json')
   if not sum(v['total'] for v in row['legibility']) or dest.exists():continue
   with application(b,f,int(width)) as (tab,errors):
    p=tab();p.wait_for_timeout(1100)
    old=[fr.evaluate(get(root/'legibility.js')) for fr in p.frames]
    new=[fr.evaluate(get(root/'visible.js')) for fr in p.frames]
    result=dict(source=matches(f)['output'],old=old,new=new,errors=errors,image=sha(p.screenshot(path=dest.with_suffix('.jpg'),quality=83)))
    print(path.stem,width,[v['total'] for v in old],[v['total'] for v in new])
    dest.write_text(json.dumps(result))
 b.close()
