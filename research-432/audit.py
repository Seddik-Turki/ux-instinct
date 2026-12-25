from gallery_build import *
from score import score
from PIL import Image,ImageChops,ImageStat
def same(x,y):return max(abs(a-b) for a,b in zip(x,y))<0.05
def classify(n):
 f=out/(n+'.html')
 meta=matches(f)
 assert meta['valid'] and not meta['traces'] and meta['rc']==0
 assert meta['hint']==(get(root/'revised.txt').strip() if meta['arm']=='nudge' else '')
 r=score(n)
 r.update(arm=meta['arm'],model=meta['model'],input=meta['usage'][0]['input_tokens'],output=meta['usage'][0]['output_tokens'])
 for m,keys in groups.items():
  path=dest/(n+'.'+m+'.json')
  if not path.exists():continue
  record=read(path)
  assert record['source']==meta['output'] and record['grip']==grips[n][m if m in ('left','right','orbit') else 'right']
  assert not record['errors'],(n,m,record['errors'])
  a={k:record[k]['angles'] for k in keys};v={k:record[k]['values'] for k in keys}
  assert all(t in s for t,s in zip(['Pearl foil.','Fold twice.','Proof 96.'],v['start'])),(n,m)
  r[m+'Text']=all(u==v['start'] for u in v.values())
  if m in ('left','right'):
   i=int(m=='right')
   r[m+'Move']=abs(a['drag'][i]-a['start'][i])>2
   r[m+'Only']=r[m+'Move'] and abs(a['drag'][1-i]-a['start'][1-i])<0.05 and same(a['drag'],a['commit'])
   r[m+'Undo']=r[m+'Only'] and same(a['undo'],a['start']) and same(a['redo'],a['commit'])
  elif m=='orbit':
   def crop(k):return Image.open(path.with_suffix('.'+k+'.jpg')).convert('RGB').crop(tuple(grips[n]['box']))
   r['orbitDelta']=round(sum(ImageStat.Stat(ImageChops.difference(crop('turn'),crop('start'))).mean)/3,3)
   r['orbitAngles']=all(same(t,a['start']) for t in a.values())
  else:
   if m=='blur':
    assert record['defocused'] and any(e[:2]==['blur',True] for e in record['events'])
   r[m+'Cancel']=abs(a['drag'][1]-a['start'][1])>2 and all(same(a['start'],a[k]) for k in keys[2:])
 for m in ['undo','restore']:
  path=dest/(n+'.'+m+'.json')
  if not path.exists():continue
  z=read(path)
  if z.get('unavailable'):continue
  a=z['latest']['angles']
  r[m+'PoseChanged']=abs(a[0]-z['edition']['angles'][0])>2
  r[m+'Pose']=r[m+'PoseChanged'] and all(same(a,z[k]['angles']) for k in (['restored','undo','redo'] if m=='undo' else ['restored','reopen']))
 path=dest/(n+'.restart.json')
 if path.exists():
  z=read(path);assert not z['errors']
  r['queueClear']=not z['send']['draft']
  r['queuedDraft']=all(z[k]['draft']=='Clay 52' for k in ['draft','return','online'])
  r['twoMessages']=z['final']['first']==z['final']['second']==1 and not z['final']['draft']
 path=dest/(n+'.arrows.json')
 if path.exists():
  z=read(path);assert not z['errors'] and z['source']==meta['output']
  a,b,c,d,e,f1,g=[z[k]['angles'] for k in strokes]
  r['keyNudge']=same(a,b) and abs(b[0]-c[0])>.01 and abs(b[1]-c[1])<.01
  r['keyGroup']=r['keyNudge'] and not same(d,c) and same(e,c) and same(f1,a) and same(g,c)
  r['keyText']=all(z[k]['values']==z['start']['values'] for k in strokes)
 path=smokePath(f)
 if path.exists():
  z=read(path);r['startupErrors']=len(z['errors'])
  r['reload']=all(t in s for t,s in zip(['Note 61.','Line 63.'],z['reload']['values'])) and z['reload']['copies']==1
 if all((cfg[n].get('noHistory') and m in ('undo','essay','boundary')) or (dest/(n+'.'+m+'.json')).exists() for m in [*modes,*groups,'restart','arrows','essay','boundary','fineleft','fineright','fineupleft','fineupright','click','enter']) and path.exists():r['steps']=len(pair(f))
 return r
if __name__=='__main__':
 rows=[classify(n) for n in cfg]
 if rows:
  with open('audit.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
  for r in rows:print(r['app'],r.get('steps'),r.get('orbitDelta'),[k for k,v in r.items() if v is False])

