from common import *
dest=root.parent/'research-111'/'outputs'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for arm in ['control','revised']:
  f=root.parent/'research-98'/'outputs'/('stage1-astra-'+arm+'.html')
  matches(f)
  for w in [390,600,1280]:
   with application(b,f,w) as (tab,errors):
    p=tab()
    d=p.evaluate(get(root/'ink.js'))
    (dest/(arm+'.ink'+str(w))).write_text(json.dumps(d))
    print(arm,w,[(x['text'],len(x['hits'])) for x in d],flush=True)
 b.close()
