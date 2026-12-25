from pathlib import Path
import csv,json,hashlib
root=Path(__file__).resolve().parent
def read(p):return json.loads((root/p).read_bytes())
def rows(p):return list(csv.DictReader((root/p).open(encoding='utf8')))
audit=rows('audit.csv');precision=rows('precision.csv')
assert len(audit)==8 and len(precision)==32
summ=[]
for r in audit:
 n=r['app']
 assert r['steps']=='116'
 def ok(*keys):return all(r.get(k)=='True' for k in keys)
 def data(m):
  z=read('checks/'+n+'.'+m+'.json')
  assert z['source']==read('outputs/'+n+'.json')['output'] and not z['errors']
  return z
 def passes(group,keys):return all(group.get(k)=='True' for k in keys)
 click,enter=data('click'),data('enter')
 both=next((q for q in rows('boundary.csv') if q['app']==n),{})
 u=[q for q in rows('extra.csv') if q['app']==n]
 s=next(q for q in rows('sent.csv') if q['app'].endswith(n))
 f=[v for v in precision if v['app']==n]
 assert len(f)==4
 def grade(d):
  if d['returned']['draft']!='Proof 56':return 'draft lost'
  if d['passed']:return 'yes'
  if d is click and d['returned']['disabled']:return 'disabled'
  return 'no'
 def fine(side):
  return any(q['side']==side and q['same']=='False' and q['adjust']=='20' and float(q['typical'])>=3 and passes(q,['retrace','isolated','text','escape']) for q in f)
 motion=all(ok(k+'Only') for k in ['left','right'])
 summ.append(dict(app=n,group=r['arm'],input=r['input'],output=r['output'],
  localUndo=ok('undoLabel','siblings','redo'),switch=ok('room','prose','draft','otherDraft'),
  reopen=ok('queueClear','queuedDraft','twoMessages'),click=grade(click),enter=grade(enter),sent=s['pass']=='True',revived=s['revived']=='True',
  edition=ok('restored','afterReload','chatNow','chatLater','restorePose'),
  either=len(u)==2 and all(passes(q,['restored','undo','redo','chat','pose']) for q in u),
  chain=passes(both,['fullRedo','chat','pose']),drag=motion,dragUndo=ok('leftUndo','rightUndo','leftText','rightText'),
  arrows=ok('keyGroup','keyText'),cancel=ok('escapeCancel','blurCancel','escapeText','blurText'),orbit=ok('orbitAngles') and float(r['orbitDelta'])>2,
  fine=all(fine(side) for side in ['left','right'])))
with open('combined.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=summ[0]);w.writeheader();w.writerows(summ)
for g in ['control','nudge']:
 group=[q for q in summ if q['group']==g];assert len(group)==4
 print(g,{k:sum(r[k] in (True,'yes') for r in group) for k in list(summ[0])[4:]})
 print('tokens',[(k,sum(int(r[k]) for r in group)) for k in ['input','output']])
for q in summ:print(q['app'],q['click'],q['enter'],[k for k,t in q.items() if t is False and k!='revived'])

