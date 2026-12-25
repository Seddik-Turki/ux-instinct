import trials as t
from common import *
def native(b):
 p=b.new_page(offline=True)
 p.set_content('<textarea id="note">Original</textarea><textarea id="msg"></textarea>')
 t.cfg=dict(note='#note',msg='#msg')
 r={}
 t.prepend(p,'note','Cobalt 918 ')
 t.prepend(p,'msg','Amber 147')
 for i,(k,key) in enumerate([('note','Control+z'),('msg','Control+z'),('note','Control+Shift+z'),('msg','Control+Shift+z')]):
  t.elem(p,k).press(key)
  r[i]=dict(values=t.text(p),focus=p.evaluate('document.activeElement.id'))
 print('Native',r,flush=True)
 (root/'native.json').write_text(json.dumps(r))
 p.close()
def project(tab,r):
 p=t.start(tab)
 t.prepend(p,'note','Lilac 628 ')
 t.prepend(p,'msg','Rose 235')
 p.wait_for_timeout(1250)
 t.go(p,1)
 other=t.text(p)
 t.note(p).press('Control+z')
 p.wait_for_timeout(600)
 r['undoOther']=t.text(p)==other
 t.msg(p).press('Control+Shift+z')
 p.wait_for_timeout(600)
 r['redoOther']=t.text(p)==other
 r['injected']=any('Lilac 628' in x or 'Rose 235' in x for x in t.text(p))
 t.go(p,0)
 r['firstNotes']=t.text(p)[0].startswith('Lilac 628 ')
 r['firstMessage']=t.text(p)[1]=='Rose 235'
def afterSend(tab,r):
 p=t.start(tab)
 t.prepend(p,'note','Bell 521 ')
 t.prepend(p,'msg','Gate 492')
 t.elem(p,'send').click()
 p.wait_for_timeout(600)
 t.note(p).press('Control+z')
 p.wait_for_timeout(480)
 r['cleared']=not t.msg(p).input_value()
 r['oneCopy']=t.elem(p,'log').inner_text().count('Gate 492')==1
 r['notesUndone']=not t.note(p).input_value().startswith('Bell 521 ')
 t.note(p).press('Control+Shift+z')
 p.wait_for_timeout(450)
 r['noResend']=not t.msg(p).input_value() and t.elem(p,'log').inner_text().count('Gate 492')==1
 r['notesRestored']=t.note(p).input_value().startswith('Bell 521 ')
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  if not (root/'native.json').exists():native(b)
  for stem,t.cfg in read(root/'selectors.json').items():
   f=out/(stem+'.html')
   for fn in [project,afterSend]:
    dest=f.with_suffix('.'+fn.__name__)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(errors=errors)
     fn(tab,r)
     dest.write_text(json.dumps(r))
     print(stem,fn.__name__,r,flush=True)
  b.close()

