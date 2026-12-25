from gallery_build import *
url='http://127.0.0.1:48731/398/Review'
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport={'width':width,'height':860})
  p.set_default_timeout(7000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(e.stack[:340]))
  assert p.goto(url).ok
  for i in range(4):
   p.select_option('#trial',str(i));p.wait_for_timeout(380)
   name=p.evaluate('records[index].id.slice(8)')
   side=p.evaluate('sides[index]')
   for j,label in enumerate('AB'):
    idx=int(j==side)
    f=out/(name+('-nudge' if idx else '-control')+'.html')
    p.click('#solo'+label)
    p.click('#compareSize')
    p.click('#look'+label)
    p.select_option('#testGroup',label='Introduction only')
    assert p.locator('#lookWidth').input_value()=='intro.local'
    p.click('#earlier')
    assert p.locator('#lookWidth').input_value()=='layout.390'
    for k,(img,reading) in pair(f).items():
     p.select_option('#lookWidth',k)
     p.evaluate("document.getElementById('photo').decode()")
     assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==img.read_bytes()
     assert p.locator('#reading').inner_text()==reading
     assert p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
    p.keyboard.press('Escape')
    assert not p.locator('#result').inner_text().strip()
    results.append([width,i,label])
   failures=read(root/'failures.json')
   for err in errors:
    assert i==3 and 'tell (about:srcdoc:747:26)' in err and 'about:srcdoc:1334:33' in err,err
    with open('teardown.jsonl','a') as h:h.write(json.dumps([width,i,err])+chr(10))
   errors.clear()
   print(width,i,flush=True)
  p.close()
 b.close()
Path('revision-checks.json').write_text(json.dumps(results))




