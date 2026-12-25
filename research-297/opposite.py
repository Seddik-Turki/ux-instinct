from choices import *
import choices,inspect
# Select whichever version did not open by default, using identical starting records.
with sync_playwright() as pw:
 b=pw.chromium.launch(channel="msedge")
 for name in sorted(cfg):
  if not name.endswith('nudge'):continue
  f=out/(name+'.html')
  for k in ['note','chat']:
   path=folder/(name+'.'+k+'.json')
   d=read(path)
   s=read(path.with_suffix('.choice'))
   assert d['source']==matches(f)['output'] and s['seed']==sha(path.read_bytes()) and d['setup']
   dest=path.with_suffix('.opposite')
   if dest.exists():continue
   if not s['default']:
    assert s['before']=='Birch 416 '+d['initial']
    r={**s,'reused':True}
   else:
    assert s['before']=='Hazel 527 '+d['initial']
    choices.first='Hazel 527 '
    choices.target='Birch 416 '
    exec(inspect.getsource(recover).replace('Hazel 527','Birch 416'),vars(choices))
    with application(b,f,1280) as (tab,errors):
     r=dict(source=d['source'],seed=sha(path.read_bytes()),errors=errors,reused=False)
     test(tab,name,k,d,r)
     assert r['before']==s['before'] and r['selected']=='Birch 416 '+d['initial'] and not errors
   assert not r['default'] and r['chosen']
   dest.write_text(json.dumps(r))
   print(name,k,r['reused'],r['ok'],flush=True)
 b.close()
