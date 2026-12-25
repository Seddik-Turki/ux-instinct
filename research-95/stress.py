import trials as t
from common import *
prev=root.parent/'research-92'
def snapshot(p):
 return dict(chat=t.msg(p).input_value(),notes=t.note(p).input_value()[:17],sent=t.elem(p,'log').inner_text().count('Fern 905'),active=p.evaluate('document.activeElement.tagName'))
def probe(tab,mode):
 p=t.start(tab)
 reverse=mode=='reverse'
 if reverse:t.go(p,1)
 t.prepend(p,'note','Cloud 318 ')
 t.prepend(p,'msg','Fern 905')
 p.wait_for_timeout(1180)
 r=dict(before=snapshot(p))
 assert r['before']['chat']=='Fern 905' and r['before']['notes'].startswith('Cloud 318 ')
 if mode=='sent':
  t.elem(p,'send').click()
  p.wait_for_timeout(720)
 else:t.go(p,0)
 if reverse:
  pass
 elif mode=='occupied':
  t.go(p,1)
  t.prepend(p,'msg','Local 633')
  p.wait_for_timeout(1050)
  t.go(p,0)
  t.prepend(p,'msg','New 717 ')
  p.wait_for_timeout(1100)
  t.go(p,1)
 r['start']=snapshot(p)
 if mode=='sent':assert r['start']['sent']==1 and r['start']['chat']==''
 if reverse:assert not r['start']['chat']
 if mode=='occupied':assert r['start']['chat']=='Local 633'
 t.note(p).press('Control+z')
 p.wait_for_timeout(350)
 r['undo']=snapshot(p)
 t.msg(p).press('Control+Shift+z')
 p.wait_for_timeout(960)
 r['redo']=snapshot(p)
 r['saved']=saved(p)
 p.close()
 q=tab()
 t.go(q,1 if mode=='occupied' else 0)
 r['reopen']=snapshot(q)
 r['safe']=all(r[k]['chat']==r['start']['chat'] and r[k]['sent']==r['start']['sent'] for k in ['undo','redo','reopen'])
 if mode!='sent':
  t.go(q,0 if mode=='occupied' else 1)
  r['origin']=snapshot(q)
  r['originOK']=r['origin']['chat']==('New 717 Fern 905' if mode=='occupied' else 'Fern 905') and r['origin']['notes'].startswith('Cloud 318 ')
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for base in [root]:
   if not (base/'selectors.json').exists():continue
   for stem,t.cfg in read(base/'selectors.json').items():
    f=base/'outputs'/(stem+'.html')
    matches(f)
    for mode in ['reverse','sent','occupied']:
     dest=out/(stem+'.'+mode)
     if dest.exists():continue
     with application(b,f,1280) as (tab,errors):
      try:r=probe(tab,mode)
      except Exception as exc:
       print(stem,mode,repr(exc)[:150],flush=True)
       continue
      assert not errors
      dest.write_text(json.dumps(r))
      print(stem,mode,r['safe'],r.get('originOK'),r['redo']['chat'],flush=True)
  b.close()

