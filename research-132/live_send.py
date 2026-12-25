from exercise import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for i in range(4):
  p=b.new_page(viewport=dict(width=1280,height=900))
  p.set_default_timeout(4200)
  p.goto('http://127.0.0.1:48731/132/Review')
  p.select_option('#trial',str(i))
  j=p.evaluate('sides[index]')
  fr=p.locator('#panels>section>iframe').nth(j).content_frame
  name=p.evaluate('records[index].id.split("-").slice(0,2).join("-")+"-nudge"')
  r=dict(name=name)
  if cfg[name].get('startupError'):
   rows.append(dict(name=name,startupError=True))
   p.close()
   continue
  try:
   p.wait_for_timeout(820)
   def click(key):
    getloc(fr,key,name).click()
    p.wait_for_timeout(750)
   click('toggle')
   m=fields(fr,name)[1]
   write(p,m,draft)
   click('send')
   m.click()
   p.keyboard.press('Control+a')
   p.keyboard.insert_text('Orchid 792')
   p.wait_for_timeout(620)
   for _ in range(3):click('toggle')
   r['count']=getloc(fr,'log',name).inner_text().count(draft)
   r['kept']=m.input_value()=='Orchid 792'
   p.click('[data-reopen="'+('AB'[j])+'"]')
   p.wait_for_timeout(1100)
   r['after']=m.input_value()=='Orchid 792'
   r['copies']=getloc(fr,'log',name).inner_text().count(draft)
  except Exception as e:r['issue']=repr(e)[:135]
  rows.append(r)
  print(r,flush=True)
  Path('liveSend.json').write_text(json.dumps(rows))
  p.close()
 b.close()
