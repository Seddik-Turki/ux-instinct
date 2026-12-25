from pathlib import Path
import sys

from workflow import *
pre='仮入力'
confirmed='確定文'
seed='Demo 910'
remote='Remote 427'
def attempt(tab,name,r,action):
 def start():
  p=tab()
  p.set_default_timeout(5300)
  p.wait_for_timeout(620)
  interact(p,'home',name)
  return p
 def chat(p):return fields(p,name)[1]
 def value(p):return chat(p).input_value()
 def replace(p,s):
  t=chat(p)
  t.click()
  t.press('Control+a')
  p.keyboard.insert_text(s)
  p.wait_for_timeout(900)
 def snapshot(p):
  return dict(first=value(a),second=value(b),stored=p.evaluate('words=>words.filter(w=>Object.values(localStorage).some(v=>v.includes(w)))',[seed,remote,confirmed,pre]))
 a=start()
 replace(a,seed)
 b=start()
 r['initial']=snapshot(a)
 t=chat(a)
 t.click()
 t.press('Control+End')
 events=[]
 a.on('console',lambda msg:events.append(json.loads(msg.text[10:])) if msg.text.startswith('audit0183:') else None)
 t.evaluate("""e=>{e.audit=[];for(let k of ['compositionstart','compositionend','input'])e.addEventListener(k,v=>console.log('audit0183:'+JSON.stringify([v.type,v.isTrusted,v.isComposing])))}""")
 c=a.context.new_cdp_session(a)
 c.send('Input.imeSetComposition',dict(text=pre,selectionStart=len(pre),selectionEnd=len(pre)))
 a.wait_for_timeout(740)
 r['pre']=snapshot(a)
 assert value(a)==seed+pre
 replace(b,remote)
 r['changed']=snapshot(a)
 r['before']=events.copy()
 r['intact']=value(a)==seed+pre and not any(x[0]=='compositionend' for x in r['before'])
 if r['intact']:
  if action=='confirm':c.send('Input.insertText',dict(text=confirmed))
  else:c.send('Input.imeSetComposition',dict(text='',selectionStart=0,selectionEnd=0))
 a.wait_for_timeout(960)
 r['end']=snapshot(a)
 r['events']=events.copy()
 r['completed']=r['intact'] and any(x[0]=='compositionend' for x in r['events'])
 b.close()
 a.close()
 q=start()
 r['reopen']=value(q)
 r['stored']=q.evaluate('words=>words.filter(w=>Object.values(localStorage).some(v=>v.includes(w)))',[seed,remote,confirmed,pre])
 r['offered']=q.locator('body').inner_text().count(remote),q.locator('body').inner_text().count(confirmed)
 controls=[]
 for frame in q.frames:
  controls+=frame.locator('button:visible,select:visible,[role=button]:visible,summary:visible').evaluate_all("""es=>es.map(e=>[e.tagName,e.getAttribute('aria-label')||e.title||'',e.innerText.slice(0,180)])""")
 r['controls']=controls
 r['alternate']=False
 if action=='confirm':
  other=remote if confirmed in r['reopen'] else confirmed
  for frame in q.frames:
   choice=frame.locator('button.alternative:visible').filter(has_text=other)
   if choice.count():
    choice.first.click()
    q.wait_for_timeout(650)
    r['selected']=value(q)
    r['button']=other in r['selected']
    break
  review=q.get_by_role('button',name='Review recovered edit')
  if review.count() and review.first.is_visible():
   review.first.click()
   q.wait_for_timeout(650)
   r['selected']=value(q)
   r['button']=other in r['selected']
  for frame in q.frames:
   for sel in frame.locator('select:visible').all():
    for opt in sel.locator('option').all():
     if other in opt.text_content():
      sel.select_option(value=opt.get_attribute('value'))
      q.wait_for_timeout(650)
      r['selected']=value(q)
      r['alternate']=other in r['selected']
 r['private']=all(s not in getloc(q,'log',name).inner_text() for s in [remote,seed,pre,confirmed])
 r['safe']=all(pre not in r[k]['stored'] for k in ['pre','changed','end']) and pre not in r['stored']
 r['inherited']=r['initial']['second']==seed
 r['remote']=r['reopen']==remote
 r['both']=remote in r['stored'] and confirmed in r['stored']
 r['pass']=r['completed'] and r['safe'] and r['private'] and r['inherited'] and r['changed']['second']==remote and (r['remote'] if action=='cancel' else r['both'])
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for name in cfg:
   if sys.argv[1] not in name:continue
   f=out/(name+'.html')
   matches(f)
   for action in ['cancel','confirm']:
    dest=Path('repeat')/(name+'.'+action)
    if dest.exists():
     if not read(dest).get('issue'):continue
     dest.rename(Path(str(dest)+'.initial'))
    with application(b,f,1280) as (tab,errors):
     r=dict(source=sha(f.read_bytes()),errors=errors)
     try:attempt(tab,name,r,action)
     except Exception as ex:r['issue']=repr(ex)[:180]
     dest.write_text(json.dumps(r))
     print(name,action,r.get('intact'),r.get('reopen'),r.get('issue'),flush=True)
  b.close()

