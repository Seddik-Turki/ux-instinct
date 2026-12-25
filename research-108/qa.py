from review import *
class Adapter:
 def __init__(self,frame,page):
  self.locator=frame.locator
  self.wait_for_timeout=page.wait_for_timeout
  self.select_option=lambda sel,**kw:frame.locator(sel).select_option(**kw)
page=sys.argv[1]
base,new=groups[page]
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 rows=[]
 for width in [1280,390]:
  p=browser.new_page(viewport=dict(width=width,height=850))
  p.set_default_timeout(6500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  assert p.goto('http://127.0.0.1:48731/108/'+page).ok
  assert p.locator('#submitVote').is_disabled()
  for i,pair in enumerate(pairs108(base,new)):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   for mode in modes:
    p.click('#both')
    p.select_option('#scenario',mode)
    p.wait_for_timeout(460)
    for j,side in enumerate('AB'):
     p.click('#solo'+side)
     selected=pair[int(p.evaluate('sides[index]')==j)]
     frame=p.locator('#panels > section > iframe').nth(j).content_frame
     t.cfg=cfg[selected.stem]
     t.note(frame).wait_for()
     if mode!='fresh':
      state=result(selected,mode)
      assert p.locator('#panels > section').nth(j).locator('.halt').count()==int(mode=='click' and state['before']!=[a,b])
      if mode=='intervene':
       panel=p.locator('#panels > section').nth(j)
       for tick,expected in enumerate(steps(selected)):
        assert panel.locator('.moment').inner_text()==expected,(selected.stem,tick)
        panel.locator('.nextMoment').click()
      t.elem(frame,'moon').click()
      p.wait_for_timeout(330)
      if mode in ('note','msg'):
       actual=t.elem(frame,mode).input_value().startswith('港')
       assert actual==(state['held'] and state['reopened']),(selected.stem,width,mode,actual)
      else:
       actual=snap(frame)
       expected=state['moon'] if mode in ('click','key','restore','intervene') else state['views'][0]
       assert actual==expected,(selected.stem,width,mode,actual,expected)
       if mode=='restore':
        from history import inspect
        texts=inspect(Adapter(frame,p),selected.stem)
        assert [v[:32] for v in texts]==read(work/'outputs'/(selected.stem+'.history'))['previews'],(selected.stem,width,[v[:32] for v in texts])
       if mode in ('restart','clear'):
        t.elem(frame,'glass').click()
        p.wait_for_timeout(330)
        assert snap(frame)==state['views'][1],(selected.stem,width,mode,snap(frame),state['views'][1])
     else:assert not t.msg(frame).input_value()
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
     assert not errors,errors
     rows.append([width,selected.stem,mode])
   print(page,width,i,len(rows),flush=True)
  p.close()
 browser.close()
 (work/('qa'+page+'.json')).write_text(json.dumps(rows))



