from camera import *
earlier=root.parent/'research-98'/'outputs'
def material(arm):
 for f in sorted(out.glob('stage*-'+arm+'.html')):
  matches(f)
  yield f
def name_button(p):
 buttons=p.locator('button:visible,[role=button]:visible').filter(has_text=re.compile(r'drum',re.I))
 if buttons.count():return buttons.first
 return p.get_by_text(re.compile(r'^drum(?:s| kit)?$',re.I)).first
def examine(tab,f,r):
 p=setup(tab)
 x,y=points(f)
 c=p.locator('canvas').first
 def cursor():return c.evaluate('e=>getComputedStyle(e).cursor')
 rect=c.bounding_box()
 p.mouse.move(rect['x']+17,rect['y']+18)
 r['empty']=cursor()
 p.mouse.move(x,y)
 r['over']=cursor()
 p.mouse.down()
 r['held']=cursor()
 p.mouse.up()
 r['feedback']=r['empty'] not in ('grab','grabbing') and r['over']=='grab' and r['held']=='grabbing'
 p.close()
 p=setup(tab)
 start=r['start']=coordinates(p)
 button=name_button(p)
 button.click(timeout=3500)
 r['selector']=button.evaluate('e=>[e.tagName,e.tabIndex,e.getAttribute("role")]')
 def focused():return name_button(p).evaluate('e=>e===document.activeElement||e.contains(document.activeElement)')
 r['focus']=focused()
 before=p.evaluate('scrollY')
 a=r['right']=key(p,'ArrowRight')
 r['moved']=isolated(start,a) and a[1][0]>start[1][0]
 r['retained']=focused()
 r['stationary']=p.evaluate('scrollY')==before
 if r['moved']:
  r['undo']=key(p,'Control+z')==start
  r['redo']=r['undo'] and key(p,'Control+Shift+z')==a
 p.locator('button,[role=button]').filter(has_text=re.compile('top',re.I)).first.click(timeout=3000)
 p.wait_for_timeout(600)
 name_button(p).click(timeout=3000)
 start=r['topStart']=coordinates(p)
 before=p.evaluate('scrollY')
 y0=r['beforePoint']=p.locator('canvas').first.evaluate(find)[0]
 for _ in range(3):p.keyboard.press('ArrowUp')
 p.wait_for_timeout(360)
 z=r['topUp']=coordinates(p)
 y1=r['afterPoint']=p.locator('canvas').first.evaluate(find)[0]
 r['topMoved']=isolated(start,z) and z[1][1]!=start[1][1]
 r['screenUp']=y1[1]<y0[1] if y1 and y0 else None
 r['noScroll']=p.evaluate('scrollY')==before
 r['topFocus']=focused()
 for _ in range(3):p.keyboard.press('ArrowDown')
 r['returned']=r['topMoved'] and coordinates(p)==start
 p.close()
 p=setup(tab)
 r['tab']=False
 for _ in range(22):
  p.keyboard.press('Tab')
  if focused():
   r['tab']=True
   break
 if r['tab']:
  r['tabMove']=isolated(coordinates(p),key(p,'ArrowRight'))
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge')
  for arm in sys.argv[1:]:
   for f in material(arm):
    dest=out/(f.stem+'.navigation')
    if dest.exists() or not f.with_suffix('.1280').exists():continue
    with application(browser,f,1280) as (tab,errors):
     r=dict(errors=errors)
     try:examine(tab,f,r)
     except Exception as ex:r['issue']=repr(ex)[:200]
     dest.write_text(json.dumps(r))
     print(f.stem,r.get('moved'),r.get('tabMove'),r.get('feedback'),r.get('issue'),flush=True)
  browser.close()

