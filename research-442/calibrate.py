from check import *
folder=root/'calibration';folder.mkdir(exist_ok=True)
def calibrate(b,n):
 f=out/(n+'.html')
 r=dict(source=matches(f)['output'])
 with application(b,f,1280) as (tab,errors):
  def opening():
   p=tab();p.wait_for_timeout(760);ready(p,n);return p
  p=opening()
  idx=cfg[n].get('idx',0)
  def move(p,k):
   spec=grips[n][k]
   before=angles(p,n);gesture(p,spec);p.wait_for_timeout(610);after=angles(p,n)
   path=folder/(n+'.'+k+'.jpg')
   r[k]=dict(spec=spec,before=before,after=after,image=sha(p.screenshot(path=path,quality=78)))
   print(n,k,before,after,flush=True)
  move(p,'first');q=opening();move(q,'second')
  r['errors']=errors
 with application(b,f,1280) as (tab,errors):
  p=opening();show(p,n,'chat');ready(p,n)
  for k in ['left','right']:move(p,k)
  r['errors']+=errors
 (folder/(n+'.json')).write_text(json.dumps(r))
 assert not r['errors']
 for k in ['first','second','left','right']:
  i=idx if k!='right' else 1-idx;d=r[k]
  assert abs(d['after'][i]-d['before'][i])>2 and d['after'][1-i]==d['before'][1-i],(k,d)
 assert r['first']['after']==r['second']['before'] and abs(r['second']['after'][idx]-r['first']['before'][idx])>2
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:]:calibrate(b,n)
