from pathlib import Path
exec(Path('resize.py').read_text().split('with browser() as b:')[0])
checks=[]
with browser() as b:
 for f in sorted(dest.glob('*.html')):
  n=f.stem
  r=json.loads((dest/('504-'+n+'.json')).read_text())
  old=json.loads((home.parent/'research-510'/'frames'/('504-'+n+'.json')).read_text())
  for k in viewports:
   assert r[k]['draft'] and r[k]['chat']['focus'] and all(r[k]['send']['points']) and not r[k]['overflow']
   if k in ('start','return'):assert r[k]['image']==old[k]['image']
  for k in ('short','wide'):
   with application(b,f,390) as (tab,errors):
    p=tab();p.set_viewport_size(dict(width=390,height=844));p.wait_for_timeout(700)
    insert(p,n,'chat',sample)
    for stage in ('short','wide'):
     w,h=viewports[stage];p.set_viewport_size(dict(width=w,height=h));p.wait_for_timeout(600)
     if stage==k:break
    t=locate(p,n,'chat');btn=locate(p,n,'send')
    assert val(t)==sample and all(btn.evaluate(measure)['points'])
    x,y,a,c=btn.evaluate(measure)['box']
    p.mouse.click(x+a/2,y+c/2);p.wait_for_timeout(700)
    body=' '.join(p.locator('body').inner_text().split())
    assert not val(t) and body.count(' '.join(sample.split()))==1 and not errors,(n,k,len(val(t)),body.count(' '.join(sample.split())))
    checks.append([n,k]);p.close()
(home/'sent.json').write_text(json.dumps(checks));print(checks)

