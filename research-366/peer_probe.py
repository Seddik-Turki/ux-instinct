from remote_gallery import *
def probe(p,n,label):
 p.click('#solo'+label)
 p.wait_for_timeout(630)
 a=p.locator('#panels>section>iframe[title="Version '+label+'"]').first.element_handle().content_frame()
 def snap(z,k):
  r[k]=dict(note='Frond 215' in value(field(z,n,'note')),chat=value(field(z,n,'chat')),copies=loc(z,n,'log').inner_text().count('Amber 536'))
 def openlinked():
  with p.context.expect_page() as e:p.get_by_role('button',name='Link tab '+label,exact=True).click()
  q=e.value;q.set_default_timeout(6400)
  z=q.locator('iframe').first.element_handle().content_frame()
  q.wait_for_timeout(910)
  return q,z
 def typehere(t,text):
  t.click();t.press('Control+Home');p.keyboard.insert_text(text)
  p.wait_for_timeout(600)
 r={}
 act(a,n,'home')
 typehere(field(a,n,'note'),'Frond 215 ')
 typehere(field(a,n,'chat'),'Amber 536')
 p.wait_for_timeout(700);snap(a,'typed')
 q,b=openlinked()
 assert value(field(b,n,'chat'))=='Amber 536'
 act(b,n,'send');q.wait_for_timeout(1200);snap(b,'delivered')
 p.bring_to_front();p.wait_for_timeout(800);snap(a,'returned')
 for step,key in [('undo','Control+z'),('redo','Control+Shift+z')]:
  field(a,n,'chat').click();p.keyboard.press(key)
  p.wait_for_timeout(450);snap(a,step)
 field(a,n,'chat').fill('Quartz 814')
 p.wait_for_timeout(690);snap(a,'later')
 q.close()
 p.wait_for_timeout(520);q,c=openlinked()
 snap(c,'fresh');q.close()
 raw=read(lab/(n+'.json'))
 return dict(diffs=[k for k in r if raw[k]!=r[k]],trace=r)

with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for i in range(4):
  p=b.new_page(viewport=dict(width=1280,height=860))
  p.set_default_timeout(6000)
  assert p.goto('http://127.0.0.1:48731/366/Review').ok
  p.select_option('#trial',str(i))
  for j,label in enumerate('AB'):
   p.wait_for_timeout(440)
   n=p.evaluate('records[index].id.slice(8)')+('-nudge' if j==p.evaluate('sides[index]') else '-control')
   dest=lab/(n+'.linked')
   if not dest.exists():
    try:r=probe(p,n,label)
    except Exception as e:r={'issue':str(e)[:1300]}
    print(n,r.get('diffs'),r.get('issue'),flush=True)
    dest.write_text(json.dumps(r,indent=2))
  p.close()
 b.close()
