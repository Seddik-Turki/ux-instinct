from branch import *
exec(get(base/'selection.py').split('trial=test')[0])
name='show1-astra-nudge'
src=out/(name+'.html')
meta=matches(src)
raw=get(src)
anchor='if(!keyGroup||keyGroup.id!==i||keyGroup.key!==e.key){'
assert raw.count(anchor)==1
s=raw.replace(anchor,anchor+'\n    if(e.repeat)return;')
lab=base/'diagnostic'
lab.mkdir(exist_ok=True)
target=lab/'guard.html'
target.write_bytes(s.encode())
target.with_suffix('.json').write_text(json.dumps(dict(source=meta['output'],output=sha(target.read_bytes()))))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for repeat in range(2):
  for mode in ['retarget','fresh','repeat','cancel']:
   for f in [src,target]:
    path=lab/f'{repeat}-{mode}-{f.stem}.json'
    if path.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(errors=errors)
     (test if mode in ['retarget','fresh'] else trial)(tab,name,r,mode)
     path.write_text(json.dumps(r))
     print(repeat,mode,f.stem,r['pass'],flush=True)
 b.close()
