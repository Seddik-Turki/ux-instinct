from handoff import *
study=int(sys.argv[1])
url=f'http://127.0.0.1:48731/{study}/Review'
cfg.update(read(root.parent/f'research-{study}'/'selectors.json'))
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(6500)
 assert p.goto(url).ok
 for i in range(4):
  p.select_option('#trial',str(i));p.wait_for_timeout(590)
  side=p.evaluate('sides[index]')
  for j,label in enumerate('AB'):
   if study!=382:raise ValueError(study)
   n=p.evaluate('records[index].id.slice(8)')+('-nudge' if j==side else '-control')
   if cfg[n].get('fatal'):continue
   r=read(shots/(str(study)+'-'+n+'.same.json'))
   p.click('#solo'+label)
   p.wait_for_timeout(710)
   z=p.locator('#panels>section.active>iframe').first.element_handle().content_frame()
   print('primary',n,label,flush=True)
   t=field(z,n,'chat')
   t.click();t.press('Control+Home');p.keyboard.insert_text(first)
   p.wait_for_timeout(790)
   assert value(t)==first
   with p.context.expect_page() as e:p.get_by_role('button',name='Link tab '+label,exact=True).click()
   q=e.value;q.set_default_timeout(7000)
   iframe=q.locator('iframe').first
   iframe.wait_for(state='visible');q.wait_for_timeout(950)
   peer=iframe.element_handle().content_frame()
   print('secondary',n,label,flush=True)
   u=field(peer,n,'chat')
   assert value(u)==r['peer']['chat'],(n,value(u),r['peer']['chat'])
   if 'sent' in r:
    u.click()
    if 'send' in cfg[n]:act(peer,n,'send')
    else:u.press('Enter')
    q.wait_for_timeout(950)
    p.bring_to_front();p.wait_for_timeout(620)
    assert loc(peer,n,'log').inner_text().count(first)==r['sent']['count'],n
    assert value(field(z,n,'chat'))==r['home']['chat'],n
    assert loc(z,n,'log').inner_text().count(first)==r['home']['count'],n
   print(n,'matched',flush=True)
   results.append(n)
   q.close()
 b.close()
Path(f'linked-{study}.json').write_text(json.dumps(results))
