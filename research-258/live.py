from pathlib import Path
import sys
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from exercise import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(5400)
  assert p.goto('http://127.0.0.1:48731/258/Review').ok
  for i in range(4):
   p.select_option('#trial',str(i+4*(n==244)))
   for j,side in enumerate('AB'):
    p.click('#solo'+side)
    p.wait_for_timeout(640)
    name='show'+str(1+i//2)+'-'+('astra' if i%2==0 else 'sol')+'-'+p.evaluate("j=>j===sides[index]?'nudge':'control'",j)
    fr=p.locator('#panels>section>iframe').nth(j).content_frame
    row=dict(w=w,name=name)
    try:
     if cfg[name].get('chatTab') and getloc(fr,'chatTab',name).is_visible():getloc(fr,'chatTab',name).click()
     field=getloc(fr,'chat',name)
     write(p,field,'Pine 826')
     assert field.input_value()=='Pine 826'
     row['ok']=True
    except Exception as e:row['issue']=repr(e)[:146];print(row,flush=True)
    rows.append(row)
    (lab/f'live{n}.json').write_text(json.dumps(rows))
   p.click('#both')
  p.close()
 b.close()
 assert len(rows)==16 and all(r.get('ok') for r in rows)
 print(n,len(rows))
