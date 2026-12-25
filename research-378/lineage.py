from handoff import *
n='show1-sol-nudge'
cfg[n]=read(root.parent/'research-376/selectors.json')[n]
f=root.parent/'research-379/draft.html'
assert read(f.with_suffix('.json'))['source']==matches(root.parent/'research-376/outputs'/(n+'.html'))['output']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in ['same','competing']:
  prefix='repair379.'+mode
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors,source=sha(f.read_bytes()))
   probe(tab,n,r,mode,prefix)
   (shots/(prefix+'.json')).write_text(json.dumps(r,indent=1))
   print(mode,r['outcome'],r.get('notes'),r.get('durable'),errors,flush=True)
 b.close()

