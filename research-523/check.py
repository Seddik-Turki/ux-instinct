from probe import *
probe=Path('visual-probe.js').read_text()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(offline=True)
 p.route('**/*',lambda r:r.abort())
 p.set_content("""<div style="height:24px;overflow:hidden"><button>top</button><br><button>scrolled off</button></div><button style="position:absolute;top:32px;left:8px">next action</button><button><svg><use href="#missing"></use></svg></button>""")
 assert [r['kind'] for r in p.evaluate(probe)]==['missing-symbol']
 for i in [36,32]:
  f=openapp(p,i,390,True)
  f.locator('#jump' if i==32 else '#rooms-toggle').wait_for(state='attached',timeout=120000)
  pre=f.evaluate(probe)
  print(i,pre,flush=True)
  assert any(r['kind']==('covered-center' if i==32 else 'check-sprite-stroke') for r in pre)
  f.evaluate(dock if i==32 else fix)
  p.wait_for_timeout(350)
  post=f.evaluate(probe)
  print(i,post,flush=True)
  assert post==[]
  if i==36:
   f.locator('#rooms-toggle').click()
   assert f.locator('#rooms-toggle').get_attribute('aria-expanded')=='true'
  else:
   f.locator('#jump').click()
   p.wait_for_timeout(500)
   assert f.evaluate("()=>{let e=document.querySelector('#messages');return e.scrollHeight-e.clientHeight-e.scrollTop<1}")
 b.close()
