from pathlib import Path
exec(Path('../research-146/live.py').read_text().split('with sync_playwright()')[0])
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(5200)
  assert p.goto('http://127.0.0.1:48731/146/Review').ok
  p.select_option('#trial','3')
  p.click('summary')
  for j in range(2):
   if w==390:p.click('#solo'+'AB'[j])
   fr=p.locator('#panels>section>iframe').nth(j)
   panel=Panel(p,fr.content_frame)
   label=name_button(panel)
   label.wait_for()
   name=p.evaluate('j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])]',j)
   for delay in [0,55,0,55,0,55]:
    before=coordinates(panel)
    label.click()
    focus=label.evaluate('e=>[e===document.activeElement,document.activeElement.tagName,document.hasFocus()]')
    p.keyboard.down('ArrowRight')
    p.wait_for_timeout(delay)
    first=coordinates(panel)
    for _ in range(6):
     p.keyboard.down('ArrowRight')
     if delay:p.wait_for_timeout(delay)
    p.keyboard.up('ArrowRight')
    p.wait_for_timeout(250)
    after=coordinates(panel)
    right=isolated(before,after) and after[1][0]>first[1][0]>before[1][0]
    if after!=before:p.keyboard.press('Control+z')
    p.wait_for_timeout(180)
    undo=coordinates(panel)==before
    rows.append(dict(name=name,width=w,ms=delay,focus=focus,before=before,first=first,after=after,right=right,undo=undo))
    print(name,w,delay,right,undo,focus,flush=True)
    Path('timing.json').write_text(json.dumps(rows,indent=2))
    if not undo:
     p.select_option('#trial','2')
     p.select_option('#trial','3')
     p.click('summary')
     if w==390:p.click('#solo'+'AB'[j])
     label.wait_for()
  p.close()
 b.close()
