from common import *
import trials as t
here=root
prev=here.parent/'research-95'
old=here.parent/'research-92'
cfg={**read(prev/'selectors.json'),**{k:v for k,v in read(old/'selectors.json').items() if 'control' in k}}
if (here/'selectors.json').exists():cfg.update(read(here/'selectors.json'))
files={}
for name in cfg:
 base=old if 'control' in name else prev if 'scoped' in name else here
 f=base/'outputs'/(name+'.html')
 meta=matches(f)
 if base==here:assert meta['hint']==get(here/'proposed.txt').strip()
 if base!=prev:files[name]=[None,f]
def elem(p,k):
 sel=t.cfg[k]
 if sel.startswith('frame:'):
  return p.locator(sel[6:]).first.content_frame.locator('textarea:visible').first
 return p.locator(sel).first
def pairs(arm):
 for m in ['astra','sol']:
  stem='cue-'+m+'-'
  yield stem+arm,[(old if arm=='control' else prev)/'outputs'/(stem+arm+'.html'),out/(stem+'isolated.html')]

