from check import *
folder=root/'typing';folder.mkdir(exist_ok=True)
stages={'draft':'Type message','sent':'Click Send','next':'Type next draft','undo':'Undo','again':'Undo again','redo':'Redo','reopen':'Reopen'}
first='Walnut 62';second='Brass 93'
def run_case(b,n):
 f=out/(n+'.html');path=folder/f'{n}.json'
 if path.exists():return
 r=dict(source=matches(f)['output'])
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.set_default_timeout(6200);p.wait_for_timeout(950)
   show(p,n,'chat').wait_for(state='visible');return p
  def snap(k):
   p.wait_for_timeout(650)
   t=locate(p,n,'chat');log=locate(p,n,'log')
   thread=log.inner_text() if log.count() else ''
   r[k]=dict(text=val(t),active=t.evaluate('e=>e===e.ownerDocument.activeElement'),visible=t.is_visible(),sent=thread.count(first),other=thread.count(second),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=75)))
  try:
   p=visit();show(p,n,'chat').click();p.keyboard.type(first,delay=65);snap('draft')
   send=locate(p,n,'send');r['enabled']=send.is_enabled() and send.is_visible()
   if r['enabled']:send.click()
   snap('sent')
   t=show(p,n,'chat');t.click()
   if val(t):t.press('Control+a')
   p.keyboard.type(second,delay=65);snap('next')
   for k,key in [('undo','Control+z'),('again','Control+z'),('redo','Control+Shift+z')]:
    p.keyboard.press(key);snap(k)
   p.close();p=visit();snap('reopen');p.close()
  except Exception as exc:r['issue']=str(exc)[:410] or type(exc).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,r.get('issue') or [(r[k]['text'][:15],r[k]['sent']) for k in stages],flush=True)
def options():
 return '<optgroup label="Send and undo · Type each letter">'+''.join(f'<option value="typing.{k}">{desc}</option>' for k,desc in stages.items())+'</optgroup>'
def inspect_case(f):
 n=f.stem;path=folder/(n+'.json');r=read(path)
 assert r['source']==matches(f)['output']
 pics={}
 for k in stages:
  a=r[k];p=path.with_suffix('.'+k+'.jpg')
  assert a['visible'] and sha(p.read_bytes())==a['image']
  value={first:'first message',second:'next draft','':'empty'}.get(a['text'],'other text')
  pics['typing.'+k]=(p,f"Sent copies {a['sent']} · Composer {value}")
 result=dict(app=n,enabled=r['enabled'],draft=r['draft']['text']==first and not r['draft']['sent'],sent=r['sent']['sent']==1 and r['sent']['text']=='',once=all(r[k]['sent']==1 and r[k]['other']==0 for k in list(stages)[1:]),next=r['next']['text']==second,empty=all(r[k]['text']=='' for k in ['undo','again']),redo=r['redo']['text']==second,reopen=r['reopen']['text']==second,errors=len(r['errors']))
 return pics,result
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:run_case(b,n)

