"""Exercise local prototypes through their visible controls with Edge."""
import json,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
def run(b,width,scale):
 ctx=b.new_context(viewport=dict(width=width,height=1024),device_scale_factor=scale,has_touch=True,offline=True)
 p=ctx.new_page()
 p.set_default_timeout(2900)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto((root/'Compare.html').as_uri())
 report={'width':width,'scale':scale,'pairs':[]}
 for idx in range(4):
  p.locator('nav button').nth(idx).click()
  p.mouse.move(0,0)
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  apps=p.locator('.app')
  # Compare the same physical slot to prevent fractional pixel origin and shadow differences.
  pair=[]
  for i in range(2):
   apps.first.evaluate("e=>e.scrollIntoView({block:'center'})")
   p.wait_for_timeout(150)
   pair.append(apps.first.screenshot())
   apps.first.evaluate("e=>e.parentElement.parentElement.append(e.parentElement)")
  print(width,idx,'pixel parity',pair[0]==pair[1],flush=True)
  if pair[0]!=pair[1]:
   for j in range(2):(root/f"check{j}.png").write_bytes(pair[j])
  assert pair[0]==pair[1],idx
  passed=[]
  for i in range(2):
   app=apps.nth(i)
   l=app.locator
   def click(name):app.get_by_role('button',name=name,exact=True).click()
   if idx==0:
    entry=l('textarea')
    entry.fill('First proof')
    entry.press('Shift+Enter')
    assert entry.input_value().endswith('\n')
    entry.fill('First proof')
    entry.press('Enter')
    click('# Print')
    entry.fill('Second proof')
    click('Reconcile')
    assert entry.input_value()=='Second proof' and not l('.mine').count()
    click('# Studio')
    passed.append(l('.mine').count()==1)
    click('# Print')
    assert entry.input_value()=='Second proof'
   if idx==1:
    click('+ Opening line')
    click('Accept')
    lines=l('.text p').all_inner_texts()
    assert len(lines)==3
    passed.append('soft light' in lines[1] and 'direct sun' in lines[2])
    p.locator('.bar button').nth(i).click()
    l('mark').evaluate("e=>e.remove()")
    click('Accept')
    if passed[-1]:assert 'Review' in l('aside').inner_text()
   if idx==2:
    l('textarea').fill('Add a card.')
    click('Interrupt session')
    click('Resume')
    assert l('textarea').input_value()=='Add a card.'
    if l('aside button').count():click('Keep both')
    click('Save note')
    result=l('[role=status]').inner_text()
    assert 'Add a card.' in result
    passed.append('separately' in result)
   if idx==3:
    c=l('canvas')
    def center():
     c.scroll_into_view_if_needed()
     rect=c.bounding_box()
     return rect['x']+rect['width']/2,rect['y']+rect['height']/2,min(rect['width']/7.7,rect['height']/4.65)
    x,y,k=center()
    p.touchscreen.tap(x+2.14*k,y+.58*k)
    assert l('.parts button').nth(2).get_attribute('aria-pressed')=='true'
    click('Frame')
    x,y,k=center()
    p.mouse.move(x,y)
    p.mouse.down()
    p.mouse.move(x+102,y,steps=8)
    p.mouse.up()
    assert 'cap' in l('[role=status]').inner_text().lower()
    c.press('ArrowLeft')
    def pixels():
     return c.evaluate("""e=>{let g=e.getContext('2d'),w=e.width,h=e.height,d=g.getImageData(0,0,w,h).data,n=0,sum=0;
      for(let j=0;j<d.length;j+=4)if(d[j]>155&&d[j+2]<135&&d[j]>d[j+1]+12){n++;sum+=((j/4)%w)/w}
      return n?sum/n:-1}""")
    cx=pixels()
    print('cap centroid',round(cx,3),flush=True)
    c.press('Escape')
    stayed='cap' in l('[role=status]').inner_text().lower()
    assert (abs(cx-.5)<.15)==stayed
    passed.append(stayed)
    click('02 Sleeve')
    c.focus()
    c.press('f')
    assert '172%' in l('[role=status]').inner_text()
    p.set_viewport_size(dict(width=width-28,height=960))
    c.press('Escape')
    x,y,k=center()
    p.mouse.click(x+2.14*k,y+.58*k)
    assert 'cap' in l('[role=status]').inner_text().lower()
    p.set_viewport_size(dict(width=width,height=1024))
  assert sum(passed)==1,passed
  win='AB'[passed.index(True)]
  p.locator('[data-v="'+win+'"]').click()
  p.locator('#reveal').click()
  assert 'Revised side '+win in p.locator('#answer').inner_text()
  report['pairs'].append(dict(case=idx+1,rest_sha256=hashlib.sha256(pair[0]).hexdigest(),distinct_outcome=True))
 with p.expect_download() as item:p.locator('#export').click()
 rows=item.value.path().read_text().splitlines()
 assert len(rows)==5
 for row in rows[1:]:
  name,vote,revised,seen=row.split(',')
  assert vote==revised and seen=='false'
 assert not errors,errors
 ctx.close()
 return report
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-lcd-text','--disable-gpu'])
 data=[run(b,w,s) for w,s in [(1200,1),(390,2)]]
 b.close()
 (root/'browser-results.json').write_text(json.dumps(data,indent=2))




