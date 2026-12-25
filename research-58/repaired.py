from review import *
from press import durable,separate,collision,application,sync_playwright
def build_repaired():
 records=[]
 template=(root/'review.template.html').read_text(encoding='utf8')
 template=template.replace('ux-instinct-58-v1','ux-instinct-58-repair-v1').replace('round58.csv','round58-repair.csv').replace('These are unedited model outputs.','A separate model call received only the startup error and original file to attempt one repair. The main review keeps the untouched outputs.').replace('Round 58</small>','Round 58 · Startup replay</small>')
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for d in sorted((root/'corrections').iterdir()):
   if not (d/'after.json').exists() or any(x['errors'] for x in read(d/'after.json').values()):continue
   f=d/(d.name+'.html')
   meta=read(f.with_suffix('.json'))
   assert pilot.sha(f.read_bytes())==meta['output']
   src=out/f.name
   assert pilot.sha(src.read_bytes())==meta['original']
   base=d.name.rsplit('-',1)[0]
   model=read(src.with_suffix('.json'))['model']
   app=base.split('-')[0]
   if not (d/'actions.json').exists() and app=='press':
    scores={}
    for w in [390,1280]:
     scores[w]={}
     for action in [durable,separate,collision]:
      r=scores[w][action.__name__]={}
      with application(b,f,w) as (tab,errors):
       r['errors']=errors
       try:action(tab,r,w)
       except Exception as e:r['unclear']=str(e)[:140]
    (d/'actions.json').write_text(json.dumps(scores,indent=2))
   if not all((out/(base+'-'+arm+'.json')).exists() for arm in ['control','skill']):continue
   apps=[]
   for arm in ['control','skill']:
    orig=out/(base+'-'+arm+'.html')
    markup=checkapp(orig,app,model,arm,int(base[-1]))
    if orig==src:
     raw=src.read_text(encoding='utf8')
     fixed=f.read_text(encoding='utf8')
     wrap(fixed)
     original=re.sub(r'<!doctype[^>]*>','',raw,flags=re.I)
     assert markup.endswith(original)
     markup=markup[:-len(original)]+re.sub(r'<!doctype[^>]*>','',fixed,flags=re.I)
    apps.append(markup)
   records.append(dict(id=base,label='Replay · '+str(1+len(records)),model=model,apps=apps,task=tasks[app]))
  b.close()
 if records:(root/'Repaired.html').write_text(template.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
 print('Repaired pairs',len(records))
if __name__=='__main__':build_repaired()
