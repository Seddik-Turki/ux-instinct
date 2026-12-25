from pathlib import Path
import sys
study_id=sys.argv[1]
base=Path(__file__).resolve().parent/study_id
base.mkdir(exist_ok=True)
sys.path.insert(0,str(base.parent.parent/('research-'+study_id)))
from check import *
import inspect,probe
stops=['undoTyping','undoEdition','redoEdition','redoTyping']
n=sys.argv[2]
assert cfg[n].get('shared')
reference=read(dest/(n+'.boundary.json'))
assert not reference['errors'] and reference['source']==matches(out/(n+'.html'))['output']
original=inspect.getsource(probe.runone)
anchor=";snap(stage)"
assert original.count(anchor)==1
source=original.replace(anchor,anchor+"""
      if stage==stop:
       r['observed']={}
       for key in ['label','essay','chat']:
        t=show(p,n,key)
        t.wait_for(state='visible')
        p.wait_for_timeout(350)
        r['observed'][key]=dict(value=val(t),sha=sha(p.screenshot(path=path.with_suffix('.visible.'+key+'.jpg'),quality=78)))
       break""")
with browser() as b:
 for stop in sys.argv[3:] or stops:
  d=base/stop
  d.mkdir(exist_ok=True)
  ctx=dict(vars(probe),dest=d,stop=stop)
  exec(source,ctx)
  ctx['runone'](b,n,'boundary')
  r=read(d/(n+'.boundary.json'))
  assert not r['errors'] and r['source']==reference['source']
  want=reference[dict(undoTyping='edition',undoEdition='latest',redoEdition='edition',redoTyping='typed')[stop]]['values'].copy()
  want[1]=reference['latest' if stop=='undoEdition' else 'edition']['values'][1]
  want[2]='Review 94.'
  got=[r['observed'][k]['value'] for k in ['label','essay','chat']]
  print(study_id,n,stop,[a==b for a,b in zip(want,got)],r[stop]['sent'],r[stop]['angles']==reference['latest']['angles'],flush=True)
