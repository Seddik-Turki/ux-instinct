from more import *
rows=[]
for n in sorted(cfg):
 f=out/(n+'.html')
 if not (root/'recovery'/(n+'.json')).exists() or not (root/'drags'/(n+'.json')).exists():continue
 assert len(pair(f))==sum(len(g) for g in groups.values())
 a=matches(f)
 assert a['model'] in models and a['valid'] and not a['traces']
 assert a['hint']==('' if a['arm']=='control' else get(root/'revised.txt').strip())
 meta=[metrics(f,m) for m in modes]
 r=read(root/'recovery'/(n+'.json'))
 drag=read(root/'drags'/(n+'.json'))
 layout=read(root/'layout'/(n+'.json'))
 angles={k:number(drag[k]['angle']) for k,label in groups['drag']}
 assert angles['initial']==angles['fresh']==40
 moved=abs(angles['moving']-40)>2
 committed=abs(angles['committed']-40)>2
 cleanSend=[1,'']
 row=dict(app=n,model=a['model'],arm=a['arm'],chars=len(a['hint']),ready=all(x['ready'] for x in meta),errors=sum(x['errors'] for x in meta)+sum(len(v) for v in [r['errors'],drag['errors'],drag['secondErrors'],layout['errors']]),**{x['mode']:x['cycle'] for x in meta},drag=moved,cancel=moved and all(angles[k]==40 for k in ['escape','release','restored']),commit=committed,sceneHistory=committed and angles['undo']==40 and angles['redo']==angles['committed'],plan=r['plan'],draft=r['restored'],send=r['sent']==cleanSend,afterSend=r['sent']==r['undo']==r['final']==cleanSend,planFinal=r['planFinal'],flags=sum(len(v['hits'])+len(v['clips'])+int(v['overflow']>1) for v in layout['views'].values()))
 rows.append(row)
 print(n, [k for k,v in row.items() if v is False],row['flags'],row['errors'])
if rows:
 with open('report.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)



