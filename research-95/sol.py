import trials as t
from common import *
def probe(tab,r,case):
 p=t.start(tab)
 a=t.note(p).input_value()
 def undo(k):t.elem(p,k).press('Control+z');t.wait(p,240)
 def redo(k):t.elem(p,k).press('Control+Shift+z');t.wait(p,240)
 def check(k,v):
  r['actual']=t.text(p)
  r['focus']=t.elem(p,k).evaluate('e=>e===document.activeElement')
  r['values']=r['actual']==v
  r['pass']=r['values'] and r['focus']
 if case in ('notes','chat','empty'):
  first='msg' if case=='chat' else 'note'
  second='note' if first=='msg' else 'msg'
  for key in ([second] if case=='empty' else [first,second]):
   t.prepend(p,key,'Velvet 714 ' if key=='note' else 'Juniper 613')
  t.wait(p,1100)
  r['before']=t.text(p)
  undo(first)
  t.wait(p,1350)
  check(first,['Velvet 714 '+a,''] if first=='msg' else [a,'Juniper 613'])
  r['saved']=saved(p)
  p.close()
  q=tab()
  t.go(q,0)
  r['reopen']=t.text(q)
  r['persistent']=r['reopen']==r['actual']
 elif case=='branch':
  t.prepend(p,'note','Pink 388 ')
  undo('note')
  r['initialUndo']=t.text(p)==[a,'']
  t.prepend(p,'msg','Lily 153')
  redo('note')
  check('note',['Pink 388 '+a,'Lily 153'])
 elif case=='selection':
  n=t.note(p)
  n.focus()
  n.evaluate("e=>e.setSelectionRange(1,6)")
  p.keyboard.insert_text('Mint')
  t.wait(p,300)
  assert t.text(p)==[a[:1]+'Mint'+a[6:],'']
  undo('note')
  r['range']=n.evaluate('e=>[e.selectionStart,e.selectionEnd]')
  r['restored']=t.text(p)==[a,''] and r['range']==[1,6]
  redo('note')
  check('note',[a[:1]+'Mint'+a[6:],''])
 elif case=='typing':
  x=t.msg(p)
  x.focus()
  p.keyboard.type('Olive',delay=50)
  t.wait(p,350)
  undo('msg')
  r['undoValue']=t.text(p)[1]
  redo('msg')
  check('msg',[a,'Olive'])
  r['pass'] &= r['undoValue']==''
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in [95]:
   base=root.parent/f'research-{n}'
   if not (base/'selectors.json').exists():continue
   for stem,t.cfg in read(base/'selectors.json').items():
    if 'sol' not in stem:continue
    f=base/'outputs'/(stem+'.html')
    matches(f)
    for case in ['notes','chat','empty','branch','selection','typing']:
     dest=out/(stem+'.'+case)
     if dest.exists():continue
     with application(b,f,1280) as (tab,errors):
      r=dict(errors=errors)
      try:probe(tab,r,case)
      except Exception as exc:r['issue']=repr(exc)[:130]
      dest.write_text(json.dumps(r))
      print(stem,case,r.get('pass'),r.get('issue'),flush=True)
  b.close()

