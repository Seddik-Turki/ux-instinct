from save import *
def clicks(p):
 p.wait_for_timeout(450)
 return p.evaluate_handle("()=>[...document.querySelectorAll('button,select,input,[role=button],canvas')].filter(e=>e.offsetWidth)")
def test2(b,i,f):
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(690);p.set_default_timeout(4300)
  ids=clicks(p)
  d={'source':sha(f.read_bytes()),'initial':pose(p),'errors':errors,'track':[]}
  try:
   for j in [0,1]:
    t=p.locator('input[type=range]:visible').nth(j)
    a=pose(p);t.click(position=dict(x=round(t.bounding_box()['width']*(.63 if j else .29)),y=round(t.bounding_box()['height']*.5)))
    p.wait_for_timeout(300);m=pose(p)
    d['track'].append([a,m])
   d['saved']=pose(p)
   ids.get_property(str(slots[i][2])).as_element().click()
   p.wait_for_timeout(800)
   q=tab();q.wait_for_timeout(780);q.set_default_timeout(3500)
   d['reloaded']=pose(q)
   if i!=7:clicks(q).get_property('0').as_element().click()
   q.wait_for_timeout(500)
   d['options']=[(n,k)for n,k,x,y,w,h in controls(q) if 'open' in k.lower() or 'load' in k.lower() or 'current' in k.lower() or 'remove' in k.lower() or 'delete' in k.lower()]
   q.screenshot(path=f'{i}-unequal-collection.jpg')
   if i==7:el=q.locator('#collection button').first
   elif i==1:el=q.locator('[aria-label^="Open "]:visible').last
   else:el=q.get_by_role('button',name=re.compile('^(Load|Open|Current)\\b',re.I)).last
   d['selected']=el.inner_text()
   el.click();q.wait_for_timeout(700)
   d['opened']=pose(q)
   q.screenshot(path=f'{i}-unequal-opened.jpg')
  except Exception as e:d['issue']=str(e)[:120]
  Path(f'{i}-unequal-persist.json').write_text(json.dumps(d))
  print(i,d.get('saved'),d.get('opened'),d.get('issue',''),flush=True)
if __name__=='__main__':
 with browser() as b:
  for i,f in enumerate(files):test2(b,i,f)

