from pathlib import Path
import json,re
from playwright.sync_api import sync_playwright
pictures=['start','saved','first','preview','returned']
fields={'reopen':['start', 'move3', 'away', 'return', 'reopen'],'interrupt':['start', 'move0', 'move1', 'move2', 'move3', 'away', 'return', 'tap', 'undoTap', 'undoHold', 'redoHold', 'redoTap'],'hold':['start','move0','move1','move2','move3','tap','undoTap','undoHold','redoHold','redoTap']}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 count=0
 for w in [390,1280]:
  p=b.new_page(viewport=dict(width=w,height=870))
  p.set_default_timeout(8500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  p.goto('http://127.0.0.1:48731/282/Reopen')
  for i in range(4):
   p.select_option('#trial',str(i))
   p.click('summary')
   assert not p.locator('#result').inner_text()
   n='outputs'
   name=f"show{1+(i%4)//2}-"+('sol' if i%2 else 'astra')
   order=p.evaluate("['control','nudge'].map((_,j)=>j===sides[index]?'nudge':'control')")
   assert p.locator('#panels>section>iframe').count()==2
   for mode,steps in fields.items():
    n='shifts' if mode in ['shift','steady','move'] else 'outputs'
    actual='narrow' if mode=='move' else mode
    p.select_option('#method',mode)
    p.focus('#nextStep')
    for j,arm in enumerate(order):

     d=json.loads(Path('.' if mode in ['interrupt','reopen'] else '../research-277','275' if arm=='nudge' else '270',name+'-'+arm+('.reopen' if mode=='reopen' else '.json' if mode in ['interrupt','reopen'] else '.hold')).read_text())
     assert all(len(d[k])==3 for k in steps)
    for t,key in enumerate(steps):
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
     rows=p.locator('#steps tr').evaluate_all('rows=>rows.map(row=>Array.from(row.cells,c=>c.textContent))')
     for j,arm in enumerate(order):
      d=json.loads(Path('.' if mode in ['interrupt','reopen'] else '../research-277','275' if arm=='nudge' else '270',name+'-'+arm+('.reopen' if mode=='reopen' else '.json' if mode in ['interrupt','reopen'] else '.hold')).read_text())
      expected=['AB'[j]+(' · missed' if mode=='tab' and not d['reached'] else '')]+[', '.join(format(x,'.2f') for x in pos) for pos in d[key]]
      assert rows[j]==expected,(w,i,key,j,rows[j],expected)
      count+=1
     if mode=='reload' and key in pictures:
      p.wait_for_function('Array.from(document.querySelectorAll("#pictures img")).every(x=>x.complete&&x.naturalWidth)')
      import base64
      for j,arm in enumerate(order):
       image=p.locator('#pictures img').nth(j).get_attribute('src')
       assert base64.b64decode(image.split(',')[1])==Path('275' if arm=='nudge' else '270',name+'-nudge.'+key+'.jpg').read_bytes()
     if t+1<len(steps):p.keyboard.press('ArrowRight')
    p.keyboard.press('ArrowLeft')
    assert p.evaluate('step')==len(steps)-2
   assert not errors,errors
   print(w,i,count,flush=True)
  p.close()
 b.close()
 assert count==432
 Path('verification.json').write_text(json.dumps(dict(rows=count,widths=[390,1280],pairs=4)))
