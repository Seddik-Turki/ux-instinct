from common import *
import base64
lab=root
rows=[]
results=[]
fields={'handoff':['start','keys','preview','blur','released','restored'],'reload':['start','saved','first','preview','returned'],'reopen':['start','move3','away','return','reopen'],'interrupt':['start','move0','move1','move2','move3','away','return','tap','undoTap','undoHold','redoHold','redoTap'],'hold':['start','move0','move1','move2','move3','tap','undoTap','undoHold','redoHold','redoTap']}
b64=lambda f:base64.b64encode(f.read_bytes()).decode()
assert sign()['files']==read(root/'freeze.json')['files']
for i in ([1] if '--sample' in sys.argv else [1,2]):
 for model in models:
  key='show'+str(i)+'-'+model.split('-')[-1]
  if '--sample' in sys.argv and not all((out/(key+'-'+a+'.title')).exists() for a in ['control','nudge']):continue
  apps=[];probes=[];samples=[]
  for arm in ['control','nudge']:
   name=key+'-'+arm
   f=out/(name+'.html')
   meta=matches(f)
   assert meta['model']==model and meta['arm']==arm and meta['hint']==('' if arm=='control' else get(root/'revised.txt').strip())
   apps.append(render(get(f)))
   result=dict(name=name,arm=arm,model=model,digest=meta['output'])
   probe={}
   for k in [*fields,'title']:
    d=read(f.with_suffix('.'+k))
    assert d['source']==meta['output'] and not d['errors'] and not d.get('issue'),(name,k,d.get('issue'))
    if k in ['interrupt','reopen']:assert d['setup'],(name,k,d['events'])
    result[k]=d['ok']
    if k in fields:probe[k]=[d[x] for x in fields[k]]
    if k=='handoff':result.update(ready=d['ready'],cancel=d['cancel'],durable=d['durable'])
    if k=='reopen':result['moved']=d['movement']
    if k=='reload':result.update(saved=d['persistent'],leak=d['leak'],drag=d['valid'])
   probe['images']={'reload'+k:b64(f.with_suffix('.'+k+'.jpg')) for k in fields['reload']}
   for view in ['Front','Right','Back','Left']:
    path=root.parent/'research-287'/(name+'.'+view)
    v=read(Path(str(path)+'.json'))
    assert v['source']==meta['output'] and not v['errors'] and not v.get('issue'),(name,view,v.get('issue'))
    probe[view]=[v['initial'],v['final']]
    for step in ['before','after']:probe['images'][view+step]=b64(Path(str(path)+'.'+step+'.jpg'))
   near=root.parent/'research-288'
   v=read(near/(name+'.json'))
   assert v['source']==meta['output'] and not v['errors'] and not v.get('issue'),(name,v.get('issue'))
   probe['near']=[v['start'],v['end'],v['end']]
   for step in ['before','adjacent','phone']:probe['images']['near'+step]=b64(near/(name+'.'+step+'.jpg'))
   probes.append(probe)
   pics={}
   for w in [320,390,600,768,1280]:
    check=read(f.with_suffix('.'+str(w)))
    assert check['source']==meta['output'] and not check['errors']
    pics[str(w)]=b64(f.with_suffix('.'+str(w)+'.jpg'))
    result['overflow'+str(w)]=check['overflow']
   samples.append(pics)
   results.append(result)
  rows.append(dict(id='studio284-'+key,label='Daybreak · Pair '+str(len(rows)+1),model=model,apps=apps,trace=probes,samples=samples,task='Move the blue pedestal. Hold Right, release, then tap once. Undo twice and redo twice. Edit the title. Check the recorded tests to see what survives losing focus or reloading during a drag.'))
assert rows
if '--sample' not in sys.argv:
 assert len({r['digest'] for r in results})==8
 with open('results.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=results[0]);w.writeheader();w.writerows(results)
 for arm in ['control','nudge']:print(arm,{k:sum(d[k] for d in results if d['arm']==arm) for k in list(results[0])[4:]})
exec(get(root/'template.py'))
