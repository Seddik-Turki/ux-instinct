from commission import *
def loadrows(name):
 with open(name+'.csv',newline='') as h:return {x['app']:x for x in csv.DictReader(h)}
a,b=loadrows('report'),loadrows('books')
bad=read(root/'failures.json')
cases=[]
assert len(a)+len(bad)+sum(bool(c.get('blockedChat')) for c in cfg.values())==8
for k,m,arm in plan:
 n=k+'-'+m.split('-')[-1]+'-'+arm
 f=out/(n+'.html')
 v=matches(f)
 assert v['model']==m and v['arm']==arm and v['hint']==('' if arm=='control' else get(root/'revised.txt').strip())
 assert len(pair(f))==sum(len(g) for g in groups.values())
 if n not in bad and cfg[n].get('blockedChat'):
  drag=read(root/'drags'/(n+'.json'))
  assert drag['source']==v['output']
  cases.append(dict(app=n,arm=arm,started=True,reason='Chat unreachable, angle slider disconnected',localUndo=read(root/'local-edit'/(n+'.json'))['correct'],ready=False,drag=drag['moving']['angle']!=40,commit=drag['committed']['angle']!=40,cancel=drag['release']['angle']==40,sceneHistory=drag['undo']['angle']==40))
  continue
 assert n in bad or n in a and n in b
 if n in bad:
  cases.append(dict(app=n,arm=arm,started=False,reason=bad[n].splitlines()[0]))
  continue
 h=read(root/'local-edit'/(n+'.json'));assert h['source']==v['output']
 assert a[n]['errors']==b[n]['errors']=='0'
 row=dict(app=n,arm=arm,started=True,reason='',localUndo=h['correct'])
 for key in ['ready','held','empty','taps','text','drag','cancel','commit','sceneHistory','plan','draft','send','afterSend']:
  row[key]=a[n][key]=='True'
 for key,keys in [('reports',['note0','note1']),('drafts',['draft0','draft1']),('switch',['isolatedStart','onReturn']),('cleanSend',['sent0','sent1','separate0','separate1'])]:
  row[key]=all(b[n][k]=='True' for k in keys)
 cases.append(row)
columns=list(max(cases,key=len))
with open('audit.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=columns);w.writeheader();w.writerows(cases)
for arm in ['control','nudge']:
 rows=[v for v in cases if v['arm']==arm]
 print(arm,{k:sum(x.get(k)==True for x in rows) for k in columns if k not in ['app','arm','reason']})

