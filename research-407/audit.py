from trials import *
def audit(n,m):
 r=read(data/(n+'.'+m+'.json'))
 assert r['app']==n and r['mode']==m and not r['errors'] and r['source']==matches(out/(n+'.html'))['output']
 assert all(t in s for t,s in zip(['Steel clamp.','Check clearance.',prefix.strip()],r['start']['values']))
 assert any(v[:2]==['compositionstart',True] for v in r['trace']),n
 assert any(v[:3]==['input',True,True] for v in r['trace']),n
 assert r['compose']['values'][2]==prefix+'しんちゅう'
 for k in modes[m]:
  assert sha((data/(n+'.'+m+'.'+k+'.jpg')).read_bytes())==r[k]['sha']
 row=dict(app=n,mode=m,notes=all(r[k]['values'][:2]==r['start']['values'][:2] for k in modes[m]))
 if m=='enter':
  assert any(v[:4]==['keydown',True,True,'Enter'] for v in r['trace']),n
  row.update(early=r['key']['copies']>0,committed=r['commit']['values'][2].strip()==prefix+'真鍮',once=all(r[k]['copies']==r[k]['final']==1 and not r[k]['values'][2].strip() for k in ['sent','reload']))
 else:
  v=r['reopen']['values'][2]
  row.update(recovery='prefix' if v.strip()==prefix.strip() else 'preedit' if v==prefix+'しんちゅう' else 'empty' if not v else 'other',unexpected=r['reopen']['copies'])
 return row
if __name__=='__main__':
 rows=[audit(n,m) for n in cfg for m in modes if (data/(n+'.'+m+'.json')).exists()]
 for r in rows:print(r)
 if len(rows)==16:
  with open('results.csv','w',newline='') as f:
   writer=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));writer.writeheader();writer.writerows(rows)
