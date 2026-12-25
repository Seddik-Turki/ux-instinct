from pair import *
def counts(f):
 d=read(f)
 assert not d['errors'] and not d.get('issue')
 return {k:[v for v in d[k] if v.get('pixels',0)>10] for k in ['default',*views]}
def under(d):return [v for v in d if v.get('low',0)>10]
for name in patches:
 old=counts(lab.parent/'research-218'/(name+'.previous'))
 new=counts(lab/(name+'.after'))
 for a in old:
  rows={v['label']:v for v in new[a]}
  for v in under(old[a]):
   assert v['label'] in rows and rows[v['label']].get('low',0)<=10,(name,a,v)
 print(name,len(under(old['default'])),len(under(new['default'])),flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 items=[]
 for w in [390,1280]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(8000)
  assert p.goto('http://127.0.0.1:48731/221/Review').ok
  for i,name in enumerate(patches):
   p.select_option('#trial',str(i))
   assert not p.locator('#result').inner_text().strip()
   for j in [0,1]:
    p.click('#solo'+'AB'[j])
    p.wait_for_timeout(650)
    fr=p.locator('#panels>section>iframe').nth(j).content_frame
    c=fr.locator('canvas:visible').first
    c.wait_for()
    style=fr.locator('head style').all_text_contents()
    assert (patches[name] in style)==p.evaluate('j=>j===sides[index]',j)
    assert fr.locator('html').evaluate('e=>e.scrollWidth<=innerWidth+1')
    before=sha(c.screenshot())
    fr.get_by_role('button',name=re.compile('front',re.I)).first.click()
    p.wait_for_timeout(860)
    assert sha(c.screenshot())!=before
    items.append([i,w,j])
    Path('live.json').write_text(json.dumps(items))
   p.click('#both')
  p.close()
 b.close()
assert len(items)==20
