from source import *
s=get(local/'outbox.py').split('with sync_playwright()')[0]
s=s.replace(' p=tab()',' p=tab').replace('interact(p,key,name)',"getloc(p,key,name).click(timeout=3500)\n  page.wait_for_timeout(520)").replace('p.keyboard','page.keyboard').replace('p.wait_for_timeout','page.wait_for_timeout')
s=s.replace('  p.close()\n  u=tab()\n  u.wait_for_timeout(950)\n  return u',"""  page.click('[data-reopen="'+side+'"]')
  page.wait_for_timeout(1150)
  return p""")
exec(s)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 results=[]
 for i in range(4):
  page=b.new_page(viewport=dict(width=1340,height=900))
  page.set_default_timeout(4200)
  page.goto('http://127.0.0.1:48731/129/Review')
  page.select_option('#trial',str(i))
  for j,side in enumerate('AB'):
   fr=page.locator('#panels>section>iframe').nth(j).content_frame
   name=page.evaluate('j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])]',j)
   r=dict(name=name)
   try:trial(fr,name,r)
   except Exception as e:r['issue']=repr(e)[:150]
   results.append(r)
   Path('live.json').write_text(json.dumps(results))
   print(name,r.get('pass'),r.get('issue'),flush=True)
  page.close()
 b.close()
