import trials as t
from common import *
def probe(tab,f):
 p=t.start(tab)
 t.prepend(p,'note','Lilac 628 ')
 t.prepend(p,'msg','Rose 235')
 p.wait_for_timeout(1250)
 t.go(p,1)
 def snap(q):
  return dict(note=t.note(q).input_value()[:20],chat=t.msg(q).input_value(),count=t.elem(q,'log').inner_text().count('Rose 235'),focus=q.evaluate('document.activeElement.id'))
 r={'start':snap(p)}
 assert not r['start']['chat'] and not r['start']['count']
 t.note(p).press('Control+z')
 p.wait_for_timeout(600)
 r['undo']=snap(p)
 t.msg(p).press('Control+Shift+z')
 p.wait_for_timeout(1300)
 r['redo']=snap(p)
 r['stored']=saved(p)
 r['leaked']='Rose 235' in r['redo']['chat']
 r['enabled']=t.elem(p,'send').is_enabled()
 r['wrongCast']=False
 if r['leaked'] and r['enabled']:
  t.elem(p,'send').click()
  p.wait_for_timeout(700)
  r['after']=snap(p)
  r['wrongCast']=r['after']['count']>=1
 p.close()
 q=tab()
 t.go(q,1)
 r['reopened']=snap(q)
 r['persisted']=r['reopened']['count']>=1
 return r
def restore(tab,f,pairs):
 p=tab()
 p.add_init_script(script="localStorage.clear(); for(const [k,v] of "+json.dumps(pairs)+")localStorage.setItem(k,v)")
 p.reload()
 p.wait_for_timeout(350)
 t.go(p,1)
 return t.text(p)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for stem,t.cfg in read(root/'selectors.json').items():
   f=out/(stem+'.html')
   matches(f)
   dest=f.with_suffix('.transfer')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=probe(tab,f)
    assert not errors
   with application(b,f,1280) as (tab,errors):
    r['restore']=restore(tab,f,r['stored'])
    r['draftPersisted']='Rose 235' in r['restore'][1]
    assert not errors
   dest.write_text(json.dumps(r))
   print(stem,{k:v for k,v in r.items() if k not in ['stored','restore']},flush=True)
  b.close()

