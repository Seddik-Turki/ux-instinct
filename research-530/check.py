from prepare import *
import tempfile
a=read(root.parent/'research-524/freeze.json')
b=read(root/'freeze.json')
assert len(a['plan'])==len(b['plan'])==16
for x,y in zip(a['plan'],b['plan']):
 assert {k:v for k,v in x.items() if k!='digest'}=={k:v for k,v in y.items() if k!='digest'}
 assert (x['digest']==y['digest'])==(x['arm']=='control')
 assert ('4.5:1' in message(y)[0])==(y['arm']=='skill')
assert not pairs()
print('Control digests and matching verified')
with tempfile.TemporaryDirectory() as t,sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for k,style in enumerate(['color:#767676','color:#777','opacity:.3']):
  app='<style>body{background:white}button{background:white;border:0;font:16px Arial;'+style+'}</style><button>Read the next chapter</button>'
  meta=capture(browser,app,Path(t)/f'{k}.jpg',390,844)
  d=meta['contrast']
  print(k,d['scored'],d['low'],d['actions'])
  assert not meta['errors']
  assert d['low']==d['actions']==[0,1,None][k]
  assert sha((Path(t)/f'{k}.jpg').read_bytes())==meta['image']
 browser.close()
