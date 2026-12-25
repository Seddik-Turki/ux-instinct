from workflow import *
ver=root.name.split('-')[-1]
def click(fr,name,k,w):
 key=k+'Phone' if w==390 and k+'Phone' in cfg[name] else k
 for sel in ([cfg[name][key]] if isinstance(cfg[name][key],str) else cfg[name][key]):
  t=locator(fr,sel)
  if t.evaluate('e=>e.tagName')=='SELECT':t.select_option(index=int(k=='other'))
  else:t.click(timeout=4300)
def live(p,fr,name,w,r):
 click(fr,name,'home',w)
 p.wait_for_timeout(560)
 box=loc(fr,name,'chat')
 if not box.is_visible() and 'chatTab' in cfg[name]:click(fr,name,'chatTab',w)
 box.click(timeout=4300)
 p.keyboard.insert_text('Pine 826')
 p.wait_for_timeout(630)
 r['typed']=value(box)=='Pine 826'
 p.click('#compareSize')
 p.wait_for_timeout(250)
 p.keyboard.press('Escape')
 r['preserved']=value(box)=='Pine 826'
 click(fr,name,'send',w)
 p.wait_for_timeout(1200)
 r['sent']=loc(fr,name,'log').inner_text().count('Pine 826')==1 and not value(loc(fr,name,'chat'))
 r['ok']=all(r[k] for k in ['typed','preserved','sent'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(5500)
  assert p.goto('http://127.0.0.1:48731/'+ver+'/Review').ok
  for i in range(4):
   p.select_option('#trial',str(i))
   side=p.evaluate('sides[index]')
   key=p.evaluate("records[index].id.slice(8)")
   for j in range(2):
    name=key+('-nudge' if j==side else '-control')
    if len(sys.argv)>1 and sys.argv[1] not in name:continue
    p.click('#solo'+'AB'[j])
    p.wait_for_timeout(590)
    fr=p.locator('#panels>section>iframe').nth(j).content_frame
    r=dict(name=name,width=w)
    from folio_start import unavailable
    if unavailable(name):
     fr.locator('#startupFailure').wait_for()
     r.update(ok=True,started=False)
     rows.append(r)
     Path('live.json').write_text(json.dumps(rows))
     continue
    try:live(p,fr,name,w,r)
    except Exception as e:r['issue']=repr(e)[:170]
    rows.append(r)
    print(r,flush=True)
    Path('live.json' if len(sys.argv)==1 else 'spot.json').write_text(json.dumps(rows))
  p.close()
 b.close()
 assert all(d.get('ok') for d in rows)


