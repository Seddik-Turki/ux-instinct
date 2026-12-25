from branch import base,modes,steps
from samples import *

checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for page in ['Review']:
  for w in [390,1280]:
   p=b.new_page(viewport=dict(width=w,height=860))
   p.set_default_timeout(6000)
   assert p.goto('http://127.0.0.1:48731/227/'+page).ok
   for i in range(4):
    p.select_option('#trial',str(i))
    p.click('summary')
    order=p.evaluate('()=>[0,1].map(j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])])')
    assert not p.locator('#result').inner_text().strip()
    for mode in ['scopecold','scopeprior','scopelist','scopecanvas','scopeclick']+['drag'+k for k in modes+['late','latecancel','releaseonly','retarget','fresh']]+['keyblur','keysame','keyswitch','front','right','back','left','orbit','switch','touch']:
     p.select_option('#method',mode)
     for t in range(6 if mode in ['scopecold','scopeprior'] else 4 if mode.startswith('scope') else 12 if mode.startswith("drag") else 9 if mode.startswith('key') else 4 if mode=='orbit' else 8 if mode in ['switch','touch'] else 5):
      assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
      rows=p.locator('#frames tr').evaluate_all('rs=>rs.map(r=>[...r.cells].map(c=>c.textContent))')
      for j,name in enumerate(order):
       from samples import samples
       expected=samples(out/(name+'.html'))[mode][t]
       assert rows[j]==['AB'[j],*[v or 'Empty' for v in expected]],(page,i,mode,t,j,rows[j])
       if mode in views or mode=='orbit':
        img=p.locator('#shots img').nth(j)
        awaitable=img.evaluate("async e=>{await e.decode();return e.naturalWidth}")
        assert awaitable>0
        import base64
        expectedHash=read(out/(name+'.orbit'))[['initial','rotated','right','back'][t]]['shot'] if mode=='orbit' else read(out/(name+'.views'))[mode]['steps'][t]['shot']
        assert sha(base64.b64decode(img.get_attribute('src').split(',',1)[1]))==expectedHash
       checks.append([page,w,i,mode,t,j])
      if t==5 and i==0 and mode=='dragretarget':p.locator('#replay').screenshot(path=page+str(w)+'.png')
      p.click('#forwardStep')
     assert p.locator('#backStep').is_disabled()
     p.click('#forwardStep')
     p.click('#backStep')
     p.focus('#forwardStep')
     p.keyboard.press('ArrowRight')
     assert p.evaluate('step')==1
     p.focus('#backStep')
     p.keyboard.press('ArrowLeft')
     assert p.evaluate('step===0 && document.activeElement.id==="forwardStep"')
     p.keyboard.press('Control+ArrowRight')
     assert p.evaluate('step')==0
     assert p.locator('#backStep').is_disabled()
   p.close()
   print(page,w,len(checks),flush=True)
 b.close()
Path('sequence.json').write_text(json.dumps(checks))
assert len(checks)==3376



