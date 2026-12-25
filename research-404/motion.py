from probe import *
from contextlib import ExitStack
grips=read(root/'grips.json')
motion={'lower':['start','move','cancel','release','reload','fresh','commit','undo','redo'],'upper':['start','move','cancel','release','reload','fresh','commit','undo','redo'],'keys':['start','step','repeat','undo','redo']}
def angles(p,n):
 return [float(locate(p,n,k).evaluate("""e=>('value' in e ? e.value : (e.getAttribute('aria-valuenow')||e.innerText)).replace('−','-').match(/-?[0-9]+(?:[.][0-9]+)?/)[0]""")) for k in ('lower','upper')]
def gesture(p,spec):
 x,y,dx,dy=spec
 p.mouse.move(x,y);p.mouse.down()
 p.mouse.move(x+dx,y+dy,steps=10)
def capture(b,n,m):
 f=out/(n+'.html')
 path=dest/(n+'.'+m+'.json')
 if path.exists():return
 r={'source':matches(f)['output'],'mode':m}
 with ExitStack() as stack:
  tab,errors=stack.enter_context(application(b,f,1280))
  def snap(k):
   p.wait_for_timeout(260)
   r[k]={'angles':angles(p,n),'focus':p.evaluate("document.activeElement.id||document.activeElement.tagName"),'values':readall(p,n),'sha':sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=78))}
  try:
   p=tab();p.wait_for_timeout(900)
   for key,txt in zip(fields,['Brass plate. ','Two bolts. ','Try the blue finish.']):insert(p,n,key,txt)
   p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(350)
   snap('start')
   if m=='keys':
    t=locate(p,n,'upper');t.focus()
    key='ArrowRight'
    t.press(key);snap('step')
    for i in range(5):p.keyboard.down(key)
    p.keyboard.up(key);snap('repeat')
   else:
    x,y,dx,dy=r['grip']=grips[n][m]
    gesture(p,r['grip']);snap('move')
    p.keyboard.press('Escape');snap('cancel')
    p.mouse.move(x+dx*1.25,y+dy*1.25,steps=4);p.mouse.up();snap('release')
    p.reload(timeout=20000);p.wait_for_timeout(950);snap('reload')
    p.close()
    tab,extra=stack.enter_context(application(b,f,1280))
    p=tab();p.wait_for_timeout(900)
    for key,txt in zip(fields,['Brass plate. ','Two bolts. ','Try the blue finish.']):insert(p,n,key,txt)
    p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(350);snap('fresh')
    gesture(p,r['grip']);p.mouse.up();snap('commit')
   p.keyboard.press('Control+z');snap('undo')
   p.keyboard.press('Control+Shift+z');snap('redo')
  except Exception as e:r['issue']=str(e)[:260]
  r['errors']=errors+(extra if 'extra' in locals() else [])
  path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
  print(n,m,r.get('issue') or [v['angles'] for v in r.values() if type(v)==dict],errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in sys.argv[1:] or grips:
   for m in motion:capture(b,n,m)
  b.close()

