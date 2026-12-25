from gallery_build import *
rows=[]
for n in cfg:
 if not all((dest/(n+'.'+m+'.json')).exists() for m in allm):continue
 f=out/(n+'.html')
 assert len(pair(f))==27
 z=read(dest/(n+'.chat.json'));q=read(dest/(n+'.boundary.json'))
 a=z['before']['values'];assert a[2]=='Send 54.'
 assert 'Draft 67.' in z['draft']['values'][2]
 def draft(k):return z[k]['values'][2]
 def texts(k):return q[k]['values'][:2]
 row=dict(app=n,arm=matches(f)['arm'],sentOnce=all(z[k]['sent']==1 for k in allm['chat'][1:]),clear=draft('sent')=='',undoDraft=draft('undo')=='',emptyAgain=draft('again')=='',revived=any('Send 54.' in draft(k) for k in ['undo','again','redo']),redoDraft=draft('redo')=='Draft 67.',reopen=draft('reopen')=='Draft 67.',prose=all(z[k]['values'][:2]==a[:2] for k in allm['chat']))
 assert 'Glass 37.' in texts('typed')[0]
 row.update(chat=all(q[k]['sent']==1 and q[k]['values'][2]=='Review 94.' for k in allm['boundary']),pose=all(q[k]['angles']==q['latest']['angles'] for k in allm['boundary']))
 for k,e in zip(allm['boundary'],['edition',None,'edition','latest','edition','typed']):
  if e:row[k]=texts(k)==texts(e)
 row['bothUndos']=row['restored'] and row['undoTyping'] and row['undoEdition']
 row['roundTrip']=row['bothUndos'] and row['redoEdition'] and row['redoTyping'] and row['pose'] and row['chat']
 row['draftRoundTrip']=all(row[k] for k in ['sentOnce','clear','undoDraft','emptyAgain','redoDraft','reopen','prose'])
 t=read(dest/(n+'.typed.json'))
 row['typedRevived']=any('Send 54.' in t[k]['values'][2] for k in ['undo','again','redo'])
 row['typedRoundTrip']=all(t[k]['values'][2]==want and t[k]['values'][:2]==a[:2] and t[k]['sent']==1 for k,want in zip(allm['typed'][1:],['','Draft 67.','','','Draft 67.','Draft 67.']))
 x=read(dest/(n+('.equal.json' if n.endswith('control') else '.exhaust.json')))
 assert x['draft']['values'][2]=='Draft 67.' and x['undo']['values'][2]==''
 row['undoCount']=len(x['undoSteps'])
 row['staysEmpty']=not x['again']['values'][2]
 row['oldInRedo']=any('Send 54.' in v for v in x['redoSteps'])
 row['fullRecovery']=x['redo']['values'][2]==x['reopen']['values'][2]=='Draft 67.'
 row['oneCopy']=all(x[k]['sent']==1 for k in allm['exhaust'][1:])
 rows.append(row)
 print(n,[k for k,v in row.items() if v is False and k not in ['revived','typedRevived','oldInRedo']],row['revived'])
if rows:
 with open('results.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)


