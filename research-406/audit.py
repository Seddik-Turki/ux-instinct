from trials import *
def dist(a,b):return max(abs(x-y) for x,y in zip(a,b))
def audit(n,m):
 r=read(data/(n+'.'+m+'.json'))
 w=1600 if m.endswith('wide') else 1280
 assert r['app']==n and r['mode']==m and not r['errors'] and r['source']==matches(out/(n+'.html'))['output']
 assert all(t in s for t,s in zip(['Steel clamp.','Check clearance.','Test the shade.'],r['start']['values']))
 e=r['events']
 moves=[x for x in e if x[0]=='pointermove' and x[5]==1 and x[1]]
 x,y,dx,dy=grips[n][m[:5]]
 assert [t[2:5] for t in moves[-3:]]==[[1280,x+dx,y+dy],[w,x+dx,y+dy],[w,x+dx+2,y+dy]],(n,m,moves[-3:])
 assert any(x[0]=='resize' and x[1] and x[2]==w for x in e)==(w==1600)
 assert [x[0] for x in e if x[0] not in ('pointermove','resize','blur')]==['pointerdown','keydown','pointerup'],e
 assert all(x[1] for x in e if x[0] in ['keydown','pointerup','pointerdown'])
 a={k:r[k]['angles'] for k in steps}
 for k in steps:
  assert r[k]['width']==(1280 if k in ['start','drag'] else w)
  assert sha((data/(n+'.'+m+'.'+k+'.jpg')).read_bytes())==r[k]['sha']
 i=int(m.startswith('upper'))
 assert abs(a['drag'][i]-a['start'][i])>2,(n,m,a)
 return dict(app=n,mode=m,jump=max(min(dist(a[k],a[t]) for t in ['start','drag']) for k in ['settle','still']),tiny=dist(a['tiny'],a['still']),cancel=all(same(a[k],a['start']) for k in ['cancel','release','reload']),prose=all(r[k]['values'][:2]==r['start']['values'][:2] for k in steps),draft=all(r[k]['values'][2]==r['start']['values'][2] for k in steps))
if __name__=='__main__':
 rows=[]
 for n in cfg:
  for j in ['upper','lower']:
   if not (data/(n+'.'+j+'wide.json')).exists():continue
   a,b=[audit(n,j+t) for t in ['fixed','wide']]
   for d in [a,b]:
    d['excess']=round(d['tiny']-a['tiny'],3)
    d['flag']=d['jump']>1 or d['excess']>3
    rows.append(d)
   print(n,j,b['jump'],b['excess'],b['cancel'],b['prose'],b['draft'])
 if len(rows)==32:
  with open('results.csv','w',newline='') as f:
   writer=csv.DictWriter(f,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
