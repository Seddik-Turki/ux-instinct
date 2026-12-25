from pathlib import Path
exec(Path('live.py').read_text().split('with sync_playwright()')[0])
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for i in range(10):
  p=b.new_page(viewport=dict(width=1280,height=860))
  p.set_default_timeout(5000)
  p.goto('http://127.0.0.1:48731/152/Review')
  p.select_option('#trial','3')
  p.click('summary')
  p.wait_for_timeout(640)
  for j in range(2):
   p.click('#both')
   frame=p.locator('#panels>section>iframe').nth(j).content_frame
   btn=name_button(Panel(p,frame))
   btn.evaluate("""el=>{window.__trace152=[];for(const ev of ['click','pointerdown','focusin','blur','keydown','error'])window.addEventListener(ev,e=>window.__trace152.push([ev,e.target?.tagName,e.target===el,el===document.activeElement,e.repeat,e.message]),true)}""")
   r=verify_pair(p,3,j,1280)
   r['trace']=btn.evaluate('e=>window.__trace152')
   rows.append(r)
   print(i,j,r['app'],r['right'],flush=True)
   Path('focusTrace.json').write_text(json.dumps(rows))
  p.close()
 b.close()
