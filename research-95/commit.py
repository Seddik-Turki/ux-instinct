from depth import *
def probe(tab,r):
 p=t.start(tab)
 m=t.msg(p)
 a=t.text(p)[0]
 m.focus()
 session=p.context.new_cdp_session(p)
 m.evaluate("""e=>{window.log95=[];for(let name of ['input','compositionstart','compositionend'])e.addEventListener(name,v=>log95.push([name,v.inputType,v.isTrusted,v.isComposing]))}""")
 for val in ['み','みな','みなと']:
  session.send('Input.imeSetComposition',dict(text=val,selectionStart=len(val),selectionEnd=len(val)))
  p.wait_for_timeout(130)
 session.send('Input.insertText',dict(text='港'))
 t.wait(p,1250)
 r['events']=p.evaluate('log95')
 r['committed']=t.text(p)==[a,'港']
 assert r['committed']
 m.press('Control+z')
 t.wait(p,450)
 r['undo']=t.text(p)[1]
 m.press('Control+Shift+z')
 t.wait(p,450)
 r['redo']=t.text(p)[1]
 r['single']=r['undo']=='' and r['redo']=='港'
 m.press('Control+z')
 t.wait(p,310)
 p.keyboard.insert_text('Bay')
 t.wait(p,280)
 m.press('Control+Shift+z')
 t.wait(p,1150)
 r['branch']=t.text(p)[1]
 r['noRevival']=r['branch']=='Bay' and t.note(p).input_value()==a
 p.close()
 q=tab()
 t.go(q,0)
 r['reopen']=t.text(q)[1]
 r['stored']=r['reopen']=='Bay'
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in [93,92,95]:
   base=root.parent/f'research-{n}'
   if not (base/'selectors.json').exists():continue
   for stem,t.cfg in read(base/'selectors.json').items():
    f=base/'outputs'/(stem+'.html')
    matches(f)
    dest=out/(stem+'.commit')
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(errors=errors)
     try:probe(tab,r)
     except Exception as exc:r['issue']=repr(exc)[:130]
     dest.write_text(json.dumps(r))
     print(stem,{k:v for k,v in r.items() if k!='events'},flush=True)
  b.close()
