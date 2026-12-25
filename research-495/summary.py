from comparison import *
import statistics
rows=[]
for n in sys.argv[1:] or cfg:
 f=out/(n+'.html')
 assert len(gallery_pair(f,'Review'))==113
 info=matches(f)
 data=read(root/'survey'/(n+'.json'))
 row=dict(app=n,arm=info['arm'],tokens=info['usage'][-1]['output_tokens'],hint=len(info['hint']),startup=sum(len(l['errors']) for l in data.values()),overflow=max(l['overflow'] for l in data.values()),intersections=sum(i['total'] for l in data.values() for i in l['legibility']))
 for k in ['Enter','Space']:
  row[k]=read(root/'keys'/f'{n}.{k}.json')['pass']
 state=chat.inspect_case(f)[1]
 row['click']=state['sent'] and state['once']
 row['history']=not state['errors'] and all(v for k,v in state.items() if k not in ['app','arm','errors'])
 state=typed.inspect_case(f)[1]
 row['typed']=not state['errors'] and all(v for k,v in state.items() if k not in ['app','arm','errors'])
 for w in [390,680]:
  sample=read(root/'narrow'/f'{n}.{w}.json')
  row['fit'+str(w)]=all(not sample[a]['over'] and not sample[a]['logOver'] for a in ['draft','result']) and sample['result']['sent']==1 and not sample['errors']
 for m in modes:
  rr=[evidence.inspect_case(n,m,i)[1] for i in [1,2]]
  row[m]=all(a['complete'] for a in rr)
  row[m+'Shared']=all(a['shared'] for a in rr)
  row[m+'Consistent']=rr[0]['complete']==rr[1]['complete']
  row[m+'Sent']=sum(a['released']+a['replacement'] for a in rr)
 row['all']=all(row[m] for m in modes)
 rows.append(row)
 print(n,[k for k,v in row.items() if v is False or (k in ['startup','overflow','intersections'] and v)])
if len(rows)==12:
 with open('scores.csv','w',newline='') as g:
  w=csv.DictWriter(g,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 for arm in ['control','prior','nudge']:
  group=[r for r in rows if r['arm']==arm]
  assert len(group)==4
  print(arm,statistics.median(r['tokens'] for r in group),{k:sum(r[k] for r in group) for k in ['Enter','Space','click','history','typed','fit390','fit680','idle','replace','change','all']})
