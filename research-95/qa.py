from replay import *
url='http://127.0.0.1:48731'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 page=sys.argv[1]
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=830))
  p.set_default_timeout(5500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  p.goto(url+'/95/'+page)
  assert p.locator('#submitVote').is_disabled()
  for i,m in enumerate(['astra','sol']):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   for mode in ['fresh','transfer','notes','chat','empty','offline','reconnect','note','msg']:
    p.click('#both')
    p.select_option('#scenario',mode)
    p.wait_for_timeout(320)
    for j,side in enumerate('AB'):
     p.click('#solo'+side)
     frame=p.locator('iframe').nth(j).content_frame
     arm=['mixed' if page=='Revision' else 'control','scoped'][int(p.evaluate('sides[index]')==j)]
     stem=f'cue-{m}-{arm}'
     base=root if arm=='scoped' else root.parent/('research-92' if arm=='control' else 'research-93')
     f=base/'outputs'/(stem+'.html')
     cfg=read(base/'selectors.json')[stem]
     body=frame.locator(cfg['note'])
     composer=frame.locator(cfg['msg'])
     body.wait_for(state='attached')
     if mode=='fresh':
      frame.locator(cfg['moon']).click()
      a=body.input_value()
      body.click()
      body.press('Control+Home')
      p.keyboard.insert_text('Scene 592 ')
      composer.click()
      p.keyboard.insert_text('Blossom 395')
      p.wait_for_timeout(350)
      body.click()
      p.keyboard.press('Control+z')
      p.wait_for_timeout(420)
      snap=[body.input_value(),composer.input_value()]
      local=snap==[a,'Blossom 395'] and body.evaluate('e=>document.activeElement===e')
      print('live',w,stem,local,flush=True)
      assert local==read(out/(stem+'.notes'))['pass'],(stem,w,snap[0][:20],snap[1][:20])
     if mode in ('notes','chat','empty'):
      frame.locator(cfg['moon']).click()
      p.wait_for_timeout(250)
      expected=read(out/(stem+'.'+mode))['reopen']
      assert [body.input_value(),composer.input_value()]==expected,(stem,w,mode)
     if mode=='transfer':
      frame.locator(cfg['glass']).click()
      p.wait_for_timeout(320)
      assert [body.input_value(),composer.input_value()]==read(f.with_suffix('.transfer'))['restore'],(stem,w,mode)
     if mode=='reconnect':
      for k in ['moon','glass']:
       frame.locator(cfg[k]).click()
       p.wait_for_timeout(320)
       assert [body.input_value(),composer.input_value()]==read(f.with_suffix('.offline'))[k],(stem,w,mode,k)
     if mode in ['note','msg']:
      expected=read(f.with_suffix('.compose'))
      el=body if mode=='note' else composer
      assert ('みなと' in el.input_value())!=expected[mode+'Private'],(stem,w,mode,repr(el.input_value()[:18]))
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   print(w,m,errors,flush=True)
   assert not errors
  p.close()
 b.close()

