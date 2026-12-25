from traces import *
sample='--sample' in sys.argv
url=Path('sample.html').resolve().as_uri() if sample else 'http://127.0.0.1:48731/307/Review'
sizes=['568 × 320','667 × 375','720 × 360','390 × 640']
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=860))
  p.set_default_timeout(6000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  p.goto(url)
  for i in range(1 if sample else 4):
   p.select_option('#trial',str(i))
   p.click('#both')
   key=p.evaluate("records[index].id.split('-').slice(-2).join('-')")
   side=p.evaluate('sides[index]')
   order=[key+('-nudge' if j==side else '-control') for j in [0,1]]
   if sample:order=['show2-sol-control']*2
   for label in sizes:
    p.select_option('#size',label=label)
    p.wait_for_timeout(420)
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    for j in [0,1]:
     z=p.locator('#panels iframe').nth(j).element_handle().content_frame()
     assert z.evaluate('[innerWidth,innerHeight]')==list(map(int,label.split(' × ')))
   p.select_option('#size','auto')
   p.click('summary')
   for mode,steps in {**fields,**{v:['initial','final'] for v in views}}.items():
    p.select_option('#method',mode)
    saved=[read(root/'camera'/(name+'.'+mode+'.json')) if mode in views else read(out/(name+'.'+mode)) for name in order]
    p.focus('#nextStep')
    for idx,k in enumerate(steps):
     assert p.locator('#counter').inner_text()==str(idx+1)+' of '+str(len(steps))
     values=p.locator('#steps tr').evaluate_all("rs=>rs.map(r=>[...r.cells].slice(1).map(c=>c.textContent))")
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
     for j,d in enumerate(saved):
      if d.get('missing'):assert values[j]==['Action unavailable in this app']
      else:
       assert p.evaluate('v=>v.map(row=>row.map(n=>n.toFixed(2)).join(", "))',d[k])==values[j],(i,mode,k,j)
       if mode=='reload' or mode in views:
        pic=p.locator('#pictures img').nth(j).get_attribute('src')
        expected=root/'camera'/(order[j]+'.'+mode+'.'+['before','after'][idx]+'.jpg') if mode in views else out/(order[j]+'.'+k+'.jpg')
        assert base64.b64decode(pic.split(',')[1])==expected.read_bytes()
      checks.append([width,i,mode,k,j])
     p.keyboard.press('ArrowRight')
    p.keyboard.press('ArrowLeft')
    assert p.evaluate('step')==len(steps)-2
   assert not errors,errors
   print(width,i,len(checks),flush=True)
  p.close()
 b.close()
if not sample:
 assert len(checks)==720
 Path('verified.json').write_text(json.dumps(checks))
