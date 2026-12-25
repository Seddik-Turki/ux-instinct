from layout import *
dest=root.parent/'research-111'/'outputs'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for arm in ['control','revised']:
  f=root.parent/'research-98'/'outputs'/('stage1-astra-'+arm+'.html')
  matches(f)
  for w in [390,600,1280]:
   path=dest/(arm+'.layout'+str(w))
   if not path.exists():measure(b,f,w,path)
 b.close()
