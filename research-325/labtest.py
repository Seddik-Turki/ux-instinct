from choices import *
width=int(sys.argv[1])
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=width,height=860))
 p.set_default_timeout(7100)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:110]))
 assert p.goto('http://127.0.0.1:48731/325/Review').ok
 for i in range(4):
  p.select_option('#trial',str(i))
  p.click('#openLab')
  assert p.locator('#draftLab').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  side=p.evaluate('sides[index]')
  key=p.evaluate('records[index].id.slice(8)')
  for k in ['chat','note']:
   p.select_option('#labKind',k)
   for j in [0,1]:
    name=key+('-nudge' if j==side else '-control')
    d=read(folder/(name+'.'+k+'.json'))
    s=read(folder/(name+'.'+k+'.choice'))
    p.focus('#labA')
    p.keyboard.press('ArrowRight' if j else 'ArrowLeft')
    frame=p.locator('#run-'+k+'-'+str(j))
    assert frame.is_visible()
    z=frame.element_handle().content_frame()
    p.wait_for_timeout(740)
    act(z,name,'homePhone' if width==390 and 'homePhone' in cfg[name] else 'home')
    for step in s['steps']:
     r=dict(target=step['target'])
     recover(z,name,k,r)
     assert r['before']==step['before'] and r['method']==step['method'],(name,k,errors,r['method'],step['method'])
     if not step['chosen']:break
     assert r['selected']==step['selected'],(name,k)
     if k=='note':save(z,name)
     else:
      act(z,name,'send')
      p.wait_for_timeout(850)
     z.evaluate('window.wasHere=true')
     p.click('#labReopen')
     p.wait_for_timeout(1100)
     assert not z.evaluate('!!window.wasHere'),(name,k)
     act(z,name,'homePhone' if width==390 and 'homePhone' in cfg[name] else 'home')
     t=field(z,name,k)
     if k=='note':assert value(t)==step['reopen'],(name,k)
     else:
      log=loc(z,name,'log').inner_text()
      assert log.count(step['target'].strip())==step['copies'],(name,k)
      assert (step['before'].strip() in log)==step['wrong'],(name,k)
    rows.append((name,k,[x['method'] for x in s['steps']]))
  p.click('#labReset')
  p.click('#labClose')
  p.wait_for_timeout(180)
  assert not p.locator('#labFrames iframe').count() and not errors,errors
  assert not p.locator('#result').inner_text().strip()
  print(width,i,len(rows),flush=True)
 b.close()
assert len(rows)==16
Path('lab'+str(width)+'.json').write_text(json.dumps(rows))
