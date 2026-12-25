from common import *
def elem(p,k):return p.locator(cfg[k]).first
def note(p):return elem(p,'note')
def msg(p):return elem(p,'msg')
def text(p):return [note(p).input_value(),msg(p).input_value()]
def go(p,i):
 elem(p,'moon' if not i else 'glass').click()
 p.wait_for_timeout(420)
def wait(p,ms=1100):p.wait_for_timeout(ms)
def start(tab):
 p=tab()
 go(p,0)
 assert note(p).input_value() and not msg(p).input_value()
 return p
def prepend(p,k,t):
 x=elem(p,k)
 x.focus()
 x.press('Control+Home')
 p.keyboard.insert_text(t)
 wait(p,470)
def undo(tab,r):
 p=start(tab)
 a=note(p).input_value()
 prepend(p,'note','Cobalt 918 ')
 prepend(p,'msg','Amber 147')
 b='Cobalt 918 '+a
 assert text(p)==[b,'Amber 147']
 for k,key,expected,metric in [
  ('note','Control+z',[a,'Amber 147'],'noteUndo'),
  ('msg','Control+z',[a,''],'chatUndo'),
  ('note','Control+Shift+z',[b,''],'noteRedo'),
  ('msg','Control+Shift+z',[b,'Amber 147'],'chatRedo')]:
  elem(p,k).press(key)
  wait(p,330)
  r[metric]=text(p)==expected
  r[metric+'State']=[v[:25] for v in text(p)]
 r['undoIndependent']=all(r[k] for k in ['noteUndo','chatUndo','noteRedo','chatRedo'])
def compose(tab,r):
 p=start(tab)
 initial=note(p).input_value()
 prepend(p,'note','Draft 731 ')
 wait(p)
 msg(p).fill('Call 943')
 wait(p,940)
 r['base']=text(p)
 assert r['base']==['Draft 731 '+initial,'Call 943']
 for k in ['note','msg']:
  x=elem(p,k)
  x.focus()
  x.evaluate("""e=>{e.setSelectionRange(0,0);window.ev=[];for(let k of ['input','compositionend'])e.addEventListener(k,v=>ev.push([k,v.isTrusted,!!v.isComposing]))}""")
  client=p.context.new_cdp_session(p)
  client.send('Input.imeSetComposition',dict(text='みなと',selectionStart=3,selectionEnd=3))
  wait(p,1350)
  assert x.input_value().startswith('みなと') and ['input',True,True] in p.evaluate('ev')
  r[k+'Saved']=saved(p)
  r[k+'Private']=not any('みなと' in v for _,v in r[k+'Saved'])
  client.send('Input.imeSetComposition',dict(text='',selectionStart=0,selectionEnd=0))
  wait(p,1050)
  r[k+'Cancel']=text(p)==r['base']
def keys(tab,r):
 p=start(tab)
 initial=note(p).input_value()
 msg(p).fill('Lime 174')
 msg(p).press('Shift+Enter')
 wait(p,360)
 r['line']=msg(p).input_value()=='Lime 174\n' and 'Lime 174' not in elem(p,'log').inner_text()
 msg(p).fill('Scarlet 376')
 msg(p).press('Enter')
 wait(p,540)
 r['enter']=not msg(p).input_value() and elem(p,'log').inner_text().count('Scarlet 376')==1
 r['intact']=note(p).input_value()==initial
def offline(tab,r):
 p=start(tab)
 first=note(p).input_value()
 elem(p,'toggle').click()
 wait(p,600)
 r['off']=elem(p,'toggle').evaluate("e=>[e.innerText,e.getAttribute('aria-checked'),e.getAttribute('aria-label'),e.checked]")
 msg(p).fill('Raven 842')
 elem(p,'send').click()
 wait(p,590)
 r['accepted']=not msg(p).input_value()
 r['pending']=elem(p,'log').inner_text()[-180:]
 prepend(p,'note','Night 719 ')
 msg(p).fill('Amber 245')
 wait(p,1350)
 go(p,1)
 second=note(p).input_value()
 assert second and first!=second and 'Night 719' not in second
 r['otherEmpty']=not msg(p).input_value()
 prepend(p,'note','Light 352 ')
 msg(p).fill('Pine 826')
 wait(p,1350)
 r['before']=saved(p)
 for _ in range(3):
  elem(p,'toggle').click()
  wait(p,700)
 r['on']=elem(p,'toggle').evaluate("e=>[e.innerText,e.getAttribute('aria-checked'),e.getAttribute('aria-label'),e.checked]")
 r['noLeak']='Raven 842' not in elem(p,'log').inner_text()
 go(p,0)
 r['live']=text(p)==['Night 719 '+first,'Amber 245']
 wait(p)
 p.close()
 q=tab()
 r['saved']=saved(q)
 for i,(a,d,t) in enumerate([('Night 719 '+first,'Amber 245','moon'),('Light 352 '+second,'Pine 826','glass')]):
  go(q,i)
  r[t]=text(q)
  r[t+'Note']=note(q).input_value()==a
  r[t+'Draft']=msg(q).input_value()==d
  r[t+'Count']=elem(q,'log').inner_text().count('Raven 842')
 r['once']=r['accepted'] and r['moonCount']==1 and r['glassCount']==0 and r['noLeak']
 r['notes']=r['moonNote'] and r['glassNote']
 r['drafts']=r['moonDraft'] and r['glassDraft']
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for stem,cfg in read(root/'selectors.json').items():
   f=out/(stem+'.html')
   matches(f)
   for fn in [undo,keys,offline,compose]:
    dest=f.with_suffix('.'+fn.__name__)
    if dest.exists() and 'issue' not in read(dest):continue
    with application(b,f,1280) as (tab,errors):
     r=dict(errors=errors)
     try:fn(tab,r)
     except Exception as exc:r['issue']=repr(exc)[:180]
     dest.write_text(json.dumps(r))
     print(stem,fn.__name__,{k:v for k,v in r.items() if type(v)==bool or k in ('issue','errors','on','off')},flush=True)
  b.close()


