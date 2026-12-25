from replay import *
url='http://127.0.0.1:48731'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=830))
  p.set_default_timeout(5500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  p.goto(url+'/92/Review')
  assert p.locator('#submitVote').is_disabled()
  for i,m in enumerate(['astra','sol']):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   for mode in ['fresh','transfer','offline','reconnect','note','msg']:
    p.click('#both')
    p.select_option('#scenario',mode)
    p.wait_for_timeout(320)
    for j,side in enumerate('AB'):
     p.click('#solo'+side)
     frame=p.locator('iframe').nth(j).content_frame
     arm=['control','candidate'][int(p.evaluate('sides[index]')==j)]
     stem=f'cue-{m}-{arm}'
     f=out/(stem+'.html')
     cfg=read(root/'selectors.json')[stem]
     body=frame.locator(cfg['note'])
     composer=frame.locator(cfg['msg'])
     body.wait_for(state='attached')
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

