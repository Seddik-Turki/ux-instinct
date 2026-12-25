from browser import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 for width in [1220,390]:
  p=b.new_page(viewport={'width':width,'height':1000},device_scale_factor=.8)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(Path('Before-After.html').resolve().as_uri())
  p.evaluate('Promise.all([...document.querySelectorAll("figure img")].map(i=>i.decode()))')
  if width>500:p.screenshot(path='preview.png')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  n=p.evaluate("""async()=>{let n=0;for(const pair of document.querySelector('#pair').options){
   pair.selected=true;change();
   for(const w of document.querySelector('#width').options) {
    w.selected=true;
    for (const s of document.querySelector('#scene').options) {
     s.selected=true;draw();
     for(const i of document.querySelectorAll('figure img')){
      await i.decode();if(i.naturalWidth!==Number(w.value))throw Error(i.alt);n++
     }
    }
   }
  }return n}""")
  assert n==144 and not errors,(n,errors)
  p.locator('figure button').first.click()
  assert p.locator('dialog').is_visible()
  p.keyboard.press('Escape')
  assert not p.locator('dialog').is_visible()
  print(width,n,'passed')
  p.close()
 b.close()
