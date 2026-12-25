from trial import *
steps=['typed','before','after','one','two','final','reopen']
def exercise(p,j):
 name=p.evaluate('j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])]',j)
 fr=p.locator('#panels>section>iframe').nth(j).content_frame
 d=read(lab/(name+'.pending'))
 r=dict(name=name,steps=[])
 def chat():return fields(fr,name)[1]
 def key(redo=False):
  chat().focus()
  p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
  p.wait_for_timeout(420)
 def snap():
  r['steps'].append(chat().input_value() or 'Empty')
 try:
  def pane(k):
   if k in cfg[name] and getloc(fr,k,name).is_visible():
    getloc(fr,k,name).click()
    p.wait_for_timeout(430)
  pane('chatTab')
  write(p,chat(),draft)
  snap()
  key()
  snap()
  pane('scriptTab')
  if 'edit' in cfg[name]:
   getloc(fr,'edit',name).click()
   p.wait_for_timeout(420)
  t=fields(fr,name)[0]
  old=t.input_value()
  write(p,t,marker)
  assert t.input_value()==marker+old
  if 'save' in cfg[name]:getloc(fr,'save',name).click()
  p.wait_for_timeout(720)
  pane('chatTab')
  snap()
  for redo in [True,False,True]:
   key(redo)
   snap()
  r['match']=r['steps']==[d[k][0] for k in steps[:-1]]
 except Exception as ex:r['issue']=repr(ex)[:190]
 return r
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(8200)
  assert p.goto('http://127.0.0.1:48731/244/Review').ok
  rows=[]
  for i in range(4):
   p.select_option('#trial',str(i))
   p.click('summary')
   for j,side in enumerate('AB'):
    p.click('#solo'+side)
    p.wait_for_timeout(750)
    r=exercise(p,j)
    rows.append(r)
    Path(f'live{w}.json').write_text(json.dumps(rows))
    print(w,r['name'],r.get('match'),r.get('issue'),flush=True)
   p.click('#both')
  p.close()
 b.close()
