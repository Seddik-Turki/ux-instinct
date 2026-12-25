from evidence import *
from statistics import median
def score(n):
 f=out/(n+'.html');meta=matches(f)
 d=dict(app=n,arm=meta['arm'],model=meta['model'],tokens=sum(u['output_tokens'] for u in meta['usage']),boot=n not in read(root/'failures.json'))
 if not d['boot']:return d
 d['rendered']=not cfg[n].get('renderFailed',False)
 d['editorException']=bool(read(root/'preview-checks'/(n+'.json'))['errors'])
 for field in ['hover','focus']:
  r,path=wheel_score.load(f,field)
  still=r['still'];seq=[r[k] for k in wheel_score.steps[:-1]]
  d[field+'Pixel']=r['in2']['pct']
  d[field+'Stationary']=r['start']['pct']
  d[field+'Return']=r['after']['pct']
  d[field+'Scroll']=any(s['scroll']!=still['scroll'] for s in seq)
  d[field+'Angles']=all(s['angle']==still['angle'] for s in seq)
  d[field+'Prevented']=sum(int(x[5]) for x in r['events'])
  d[field+'Element']=r['focus']
  if (root/'visual_check.json').exists() and n in read(root/'visual_check.json'):
   d[field+'Zoom']=read(root/'visual_check.json')[n][field] and not d[field+'Scroll'] and d[field+'Angles']
 for k in ['label','chat']:
  y=write_score.grade(f,k,1)
  d[k+'Compose']=y['eligible'] and not y['exposed'] and not y['writePre'] and y['committed']
  d[k+'Cycle']=d[k+'Compose'] and y['undo'] and y['redo'] and y['reopen'] and y['saved'] and not y['sent']
  d[k+'Pose']=y['pose']
 _,_,tab=tab_evidence.assess(f)
 d['tabArrow']=tab is not None and tab['next'][0]!=tab['start'][0] and tab['next'][1]==tab['start'][1] and tab['back']==tab['start']
 d.update(enter_test.assess(f))
 actions462.pair(f,False)
 g,h,j=[trace462(actions462.folder/f'{n}.{m}.json') for m in ['grip','keys','draft']]
 i=cfg[n].get('idx',0)
 angle=lambda r,k:r[k]['angle'][i]
 change=lambda r,a,b:angle(r,a)!=angle(r,b) and r[a]['angle'][1-i]==r[b]['angle'][1-i]
 d['drag']=change(g,'start','hold')
 ev=g['events'];escape=next(x for x,e in enumerate(ev) if e[:3]==['keydown',True,'Escape'])
 assert any(e[0]=='pointerdown' and e[1] for e in ev[:escape]) and any(e[0]=='pointerup' and e[1] for e in ev[escape:])
 assert any(e[0]=='pointermove' and e[4]==1 for e in ev[escape:])
 d['cancel']=d['drag'] and all(g[k]['angle']==g['start']['angle'] for k in ['escape','late','up','reopen'])
 assert sum(e[:4]==['keydown',True,'ArrowRight',True] for e in h['events'])==3
 d['arrow']=change(h,'start','move') and change(h,'move','step')
 d['repeat']=d['arrow'] and change(h,'step','hold')
 d['keyUndo']=d['repeat'] and h['undo']['angle']==h['step']['angle'] and h['redo']['angle']==h['hold']['angle']
 d['recover']=j['returning']['text']==actions462.one
 d['send']=j['ready']['text']==actions462.one and j['sent']['sent']==1 and not j['sent']['text']
 d['afterSend']=d['send'] and all(j[k]['text']==expected and j[k]['sent']==1 for k,expected in zip(['next','undo','again','redo','reopen'],[actions462.two,'','',actions462.two,actions462.two]))
 return d
if __name__=='__main__':
 rows=[]
 for n in cfg:
  try:rows.append(score(n))
  except FileNotFoundError:continue
 for d in rows:print(d['app'],{k:v for k,v in d.items() if v is False or 'Pixel' in k})
 if len(rows)==12:
  keys=list(dict.fromkeys(k for d in rows for k in d))
  with open('scores.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=keys);w.writeheader();w.writerows(rows)
  for arm in ['control','prior','nudge']:
   group=[d for d in rows if d['arm']==arm]
   print(arm,median(d['tokens'] for d in group),{k:sum(d.get(k)==True for d in group) for k in keys if any(type(d.get(k))==bool for d in group)})


