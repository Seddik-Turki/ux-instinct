from study import *
import csv,statistics
rows=[]
for f in sorted(out.glob('*.html')):
 name=f.stem
 meta=read(f.with_suffix('.json'))
 assert sha(f.read_bytes())==meta['output']
 def getrow(p):
  v=read(p)
  assert v['source']==meta['output'] and not v.get('issue') and not v['errors'],(p,v.get('issue'))
  return v
 obs=getrow(root/'language'/(name+'.json'))
 r=dict(app=name,arm=meta['arm'])
 for k in ['initial','middle','caret','multiline','returned','isolated','reopened','once','destination','text','lines','pass']:
  r[k]=int(obs[k]) if k in obs else ''
 for k in ['draftStyle','messageStyle']:
  r[k]=obs.get(k,{}).get('bidi','')
 pos=getrow(f.with_suffix('.marks'))
 r['available']=int(pos['available'])
 for k in ['found','question','period','separate','sameRows']:
  r[k]=int(pos['positions'].get(k,False)) if r['available'] else ''
 r['punctuation']=int(pos['pass']) if r['available'] else ''
 prev=getrow(f.with_suffix('.preview'))
 r['preview']=int(prev['typed']=='Signal 419' and not prev['away'] and prev['sent']==1)
 r['previewBack']=int(prev['back']=='Signal 419')
 for w in [320,390,820,1280]:
  v=getrow(f.with_suffix('.long'+str(w)))
  q=v['bounds']
  r['fits'+str(w)]=int(q.get('present') and q.get('lines',0)>0 and not q.get('outside') and q.get('xscroll',9)<2 and q.get('doc',9)<2)
  r['hits'+str(w)]=int(any(x['layout']['hits'] for x in v['check']))
 for w in [390,640,1280]:
  v=getrow(f.with_suffix('.visual'+str(w)))
  r['scan'+str(w)]=int(any(x['layout']['hits'] or x['svg']['flags'] for a in ['home','other'] for x in v[a]))
 rows.append(r)
assert len(rows)==8
with open('language.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for arm in ['control','nudge']:
 a=[r for r in rows if r['arm']==arm]
 print(arm,{k:sum(r[k]==1 for r in a) for k in list(rows[0])[2:]})
 print('fit and no intersections',sum(all(r['fits'+str(w)] and not r['hits'+str(w)] for w in [320,390,820,1280]) for r in a))
