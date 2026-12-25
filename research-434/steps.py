from review434 import *
from identify434 import identify
url='http://127.0.0.1:48731/434/Review'
results=[]
revision='Revision' in sys.argv
if revision:url=url.replace('/Review','/Revision')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for width in [390,1280]:
  p=b.new_page(viewport={'width':width,'height':860})
  p.set_default_timeout(30000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(e.stack[:380]))
  assert p.goto(url).ok
  for i in range(4):
   p.select_option('#trial',str(i));p.wait_for_timeout(380)
   for j,label in enumerate('AB'):
    p.click('#solo'+label);f=identify(p)
    if width==1280:
     fr=p.locator('#panels iframe').nth(j)
     z=fr.element_handle().content_frame()
     t=show(z,f.stem,'label');t.click();t.press('Control+Home')
     p.keyboard.insert_text('Keep 85. ');p.wait_for_timeout(450)
     p.get_by_role('button',name='Full screen '+label,exact=True).click()
     p.wait_for_function("!!document.fullscreenElement")
     assert fr.evaluate('e=>e===document.fullscreenElement') and 'Keep 85.' in val(t)
     assert z.evaluate('[innerWidth,innerHeight]')==p.evaluate('[innerWidth,innerHeight]')
     p.evaluate('document.exitFullscreen()');p.wait_for_timeout(410)
     assert 'Keep 85.' in val(t)
     with p.context.expect_page() as event:p.get_by_role('button',name='Open '+label+' in a new tab').click()
     q=event.value
     q.wait_for_timeout(840)
     assert q.evaluate('window.opener===null && document.body.children.length===1')
     w=q.locator('iframe').element_handle().content_frame()
     assert 'Keep 85.' not in val(show(w,f.stem,'label'))
     q.close()
    p.click('#compareSize')
    p.click('#look'+label)
    p.select_option('#testGroup',label='Description · Wait')
    assert p.locator('#lookWidth').input_value()=='label.wait.start'
    p.click('#earlier')
    assert p.locator('#lookWidth').input_value()=='label.undo.reopen'
    expected=pair(f)
    tests=p.evaluate("""async keys=>{
     const sel=document.querySelector('#lookWidth'),pic=document.querySelector('#photo'),text=document.querySelector('#reading'),box=document.querySelector('#look');
     const out=[];
     for(const id of keys){
      sel.value=id;sel.dispatchEvent(new Event('change',{bubbles:true}));
      let digest=null;
      if(!pic.hidden){
       await pic.decode();
       const bytes=Uint8Array.from(atob(pic.src.split(',')[1]),ch=>ch.charCodeAt(0));
       digest=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),x=>x.toString(16).padStart(2,'0')).join('');
      }
      out.push([digest,text.textContent,text.innerText,box.scrollWidth-box.clientWidth])
     }
     return out
    }""",list(expected))
    for (k,(img,reading)),(digest,caption,visible,excess) in zip(expected.items(),tests,strict=True):
     assert (sha(img.read_bytes()) if img else None)==digest and caption==reading and ' '.join(visible.split())==' '.join(reading.split()) and excess<=1,(f.name,k,excess)
    p.keyboard.press('Escape')
    assert not p.locator('#result').inner_text().strip()
    results.append([width,i,label])
   failures=read(here/'failures.json')
   for err in errors:
    with open('events.jsonl','a') as h:h.write(json.dumps([width,i,err])+chr(10))
   assert not errors,errors;errors.clear()
   print(width,i,flush=True)
  p.close()
 b.close()
Path(('old-' if revision else '')+'revision-checks.json').write_text(json.dumps(results))













