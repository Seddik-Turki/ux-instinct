from probe import *
def score(n):
 blocked=cfg[n].get('noChat',False)
 row={'app':n,'chatAvailable':not blocked}
 for m,seq in modes.items():
  path=dest/(n+'.'+m+'.json')
  if not path.exists():continue
  r=read(path)
  assert r['source']==matches(out/(n+'.html'))['output'] and r['mode']==m and r['app']==n
  for k in seq:assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==r[k]['sha']
  row[m+'Errors']=len(r['errors'])
  v={k:d['values'] for k,d in r.items() if type(d)==dict and 'values' in d}
  def present(k,j):return all(t in s for t,s in zip([f'Label {j}.',f'Essay {j}.',f'Proof {j}.'][:2 if blocked else 3],v[k]))
  if m=='cross':
   assert present('edited',71)
   row.update(undoLabel=v['undo'][0]==r['initial'][0],siblings=v['undo'][1:]==v['edited'][1:],redo=v['redo']==v['edited'])
  elif m=='switch':
   assert present('first',71) and present('second',89)
   row.update(room=v['return']==v['first'],prose=v['reopen'][:2]==v['first'][:2] and v['other'][:2]==v['second'][:2],draft=v['reopen'][2]=='Last. '+v['first'][2],otherDraft=v['other'][2]==v['second'][2])
  else:
   assert all(('71.' in x and '83.' in y and '71.' in y) for x,y in zip(v['edition'][:2],v['latest'][:2])),(n,m)
   def chat(k):return r[k]['sent']==1 and v[k][2]=='Review 94.'
   def edition(k):return v[k][:2]==v['edition'][:2]
   assert blocked or 'Review 94.' in v['latest'][2],(n,m,'setup')
   row[m+'CleanDraft']=chat('latest')
   row[m+'ChatStable']=all(v[k][2]==v['latest'][2] and r[k]['sent']==r['latest']['sent'] for k in v if k not in ('edition','latest','blocked','refresh'))
   if m=='restore':
    row['firstSave']='blocked' not in r
    row['recovery']=v['recovered'][:2]==v['latest'][:2] if 'recovered' in v else 'unverified'
    row['chatRecovery']=chat('recovered') if 'recovered' in v else 'unverified'
    row.update(restored=edition('restored'),afterReload=edition('reopen'),chatNow=chat('restored'),chatLater=chat('reopen'))
   else:
    row.update(undoRestores=edition('restored') and v['undo'][:2]==v['latest'][:2],redoRestore=edition('redo'),chatThroughUndo=all(chat(k) for k in ['restored','undo','redo']))
 if blocked:
  for k in ['draft','otherDraft','restoreCleanDraft','restoreChatStable','undoCleanDraft','undoChatStable','chatRecovery','chatLater','chatThroughUndo','chatNow']:row[k]='unavailable'
 return row
if __name__=='__main__':
 rows=[score(n) for n in cfg]
 if rows:
  with open('results.csv','w',newline='') as f:
   w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
  for r in rows:print(r['app'],len(r),[k for k,v in r.items() if v is False or k.endswith('Errors') and v])




