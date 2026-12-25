from handoff_gallery import *
def probe(p,n,label):
 def capture(z):
  return dict(prose='Leaf 582' in value(field(z,n,'note')),text=value(field(z,n,'chat')),copies=loc(z,n,'log').inner_text().count('Ceramic 248'))
 def link():
  with p.context.expect_page() as e:p.get_by_role('button',name='Link tab '+label,exact=True).click()
  q=e.value
  q.set_default_timeout(6500)
  z=q.locator('iframe').first.element_handle().content_frame()
  q.wait_for_timeout(940)
  if not loc(z,n,'home').is_visible():raise AssertionError('hidden story')
  if loc(z,n,'home').get_attribute('aria-current')!='true':act(z,n,'home')
  return q,z
 p.click('#solo'+label)
 p.wait_for_timeout(620)
 a=p.locator('#panels>section>iframe[title="Version '+label+'"]').first.element_handle().content_frame()
 act(a,n,'home')
 t=field(a,n,'chat')
 t.fill('Ceramic 248')
 p.wait_for_timeout(990)
 q,b=link()
 shared=capture(b)
 p.bring_to_front()
 act(a,n,'send')
 p.wait_for_timeout(1420)
 sent=capture(a)
 q.bring_to_front()
 q.wait_for_timeout(980)
 returned=capture(b)
 t=field(b,n,'note')
 t.click();t.press('Control+Home');q.keyboard.insert_text('Leaf 582 ')
 q.wait_for_timeout(490);save(b,n)
 q.wait_for_timeout(760)
 edited=capture(b)
 q.close()
 p.wait_for_timeout(480)
 q,b=link()
 fresh=capture(b)
 q.close()
 d=read(lab/(n+'.json'))
 v=dict(shared=shared,sent=sent,returned=returned,edited=edited,fresh=fresh)
 return dict(results=v,diffs=[k for k in v if d[k]!=v[k]])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for i in range(4):
  p=b.new_page(viewport=dict(width=1280,height=860))
  p.set_default_timeout(6000)
  assert p.goto('http://127.0.0.1:48731/362/Review').ok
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
