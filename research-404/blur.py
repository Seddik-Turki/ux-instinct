from score import *
sequence=['start','commit','undo','moving','away','release','redo','reload']
def interrupted(b,n):
 f=out/(n+'.html')
 path=dest/(n+'.blur.json')
 if path.exists():return
 with application(b,f,1280) as (tab,errors):
  other=tab().context.new_page()
  p=tab()
  for t in [p,other]:p.context.new_cdp_session(t).send('Emulation.setFocusEmulationEnabled',dict(enabled=False))
  p.bring_to_front()
  r={'source':matches(f)['output'],'errors':errors}
  def snap(k):
   p.wait_for_timeout(240)
   r[k]={'angles':angles(p,n),'values':readall(p,n),'focus':p.evaluate('document.hasFocus()'),'sha':sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=75))}
  try:
   p.wait_for_timeout(850)
   for k,t in zip(fields,['Steel clamp. ','Check clearance. ','Test the shade.']):insert(p,n,k,t)
   p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(320);snap('start')
   gesture(p,grips[n]['lower']);p.mouse.up();snap('commit')
   p.keyboard.press('Control+z');snap('undo')
   # A failed Undo leaves the entire arm assembly displaced. Do not
   # attempt a grip on the old coordinates. Use the restored initial page.
   r['setup']=same(r['undo']['angles'],r['start']['angles']) and not same(r['commit']['angles'],r['start']['angles'])
   if not r['setup']:
    r['unavailable']='Initial pose was not restored. Dependent Redo check skipped.'
   else:
    x,y,dx,dy=grips[n]['upper']
    gesture(p,[x,y,dx,dy]);snap('moving')
    other.bring_to_front();p.wait_for_timeout(380)
    r['focusLost']=not p.evaluate('document.hasFocus()')
    r['hidden']=p.evaluate('document.hidden')
    p.bring_to_front();snap('away')
    p.mouse.move(x+1.2*dx,y+1.2*dy,steps=3);p.mouse.up();snap('release')
    p.keyboard.press('Control+Shift+z');snap('redo')
    p.reload(timeout=20000);p.wait_for_timeout(1000);snap('reload')
    r['moved']=abs(r['moving']['angles'][1]-r['start']['angles'][1])>2
    r['restored']=all(same(r[k]['angles'],r['start']['angles']) for k in ['away','release'])
    r['redoRestored']=same(r['redo']['angles'],r['commit']['angles'])
    r['persisted']=same(r['reload']['angles'],r['commit']['angles'])
    r['text']=all(r[k]['values']==r['start']['values'] for k in sequence)
  except Exception as e:r['issue']=str(e)[:230]
  path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
  print(n,{k:v for k,v in r.items() if type(v)==bool or k=='issue'},errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in sys.argv[1:] or grips:interrupted(b,n)
  b.close()


