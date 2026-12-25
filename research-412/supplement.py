from reconnect import *
extraModes={'network':keys,'button':['latest','restored','after']}
extraSections=[('Message after reconnect',['Draft offline','Send then type again','Connected','Close and reopen','Type same message again']),('Undo button',['Later writing','Immediately after restore','Try visible Undo'])]
def evidence(f,m):
 path=dest/(f.stem+'.'+m+'.json');r=read(path)
 assert r['source']==matches(f)['output'] and not r['errors']
 for k in extraModes[m]:
  img=path.with_suffix('.'+k+'.jpg')
  assert r[k]['sha']==sha(img.read_bytes())
 return r
def check(f):
 n=f.stem
 r=evidence(f,'network')
 assert [r[k]['online'] for k in keys]==[False,False,True,True,True]
 assert r['offline']['draft']=='Gem 64' and 'Gem 65' in r['queued']['draft']
 row=dict(app=n,cleanQueue=r['queued']['draft']=='Gem 65',oneCopy=all(r[k]['copies']==1 for k in ['online','reload']),newerDraft=all(r[k]['draft']=='Gem 65' for k in ['online','reload']),repeat=r['again']['copies']==r['reload']['copies']+1)
 r=evidence(f,'button')
 a,b,c=[r[k]['values'] for k in extraModes['button']]
 assert a[:2]!=b[:2] and b[:2]==r['edition']['values'][:2] and 'Review 94.' in a[2]
 row.update(button=r['offered'],both=c[:2]==a[:2] if r['offered'] else None,chat=c[2]==a[2]=='Review 94.' and r['after']['sent']==1 if r['offered'] else None)
 return row
if __name__=='__main__':
 rows=[check(out/(n+'.html')) for n in cfg if all((dest/(n+'.'+m+'.json')).exists() for m in extraModes)]
 if rows:
  with open('supplement.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
  for r in rows:print(r)

