from check import *
def result(f,m):
 n=f.stem;path=store/(n+'.'+m+'.json')
 z=read(path)
 assert z['source']==matches(f)['output'] and not z['errors'] and z['app']==n
 for p in z['focus']:assert len(p)==2 and sum(p)==1,p
 for k in groups[m]:
  if m=='draft' and z.get('unavailable') and k not in z:continue
  assert z[k]['image']==sha(path.with_suffix('.'+k+'.jpg').read_bytes())
 return z
def grade(n):
 f=out/(n+'.html')
 r=dict(app=n,arm=matches(f)['arm'])
 i=cfg[n].get('idx',0)
 j=1-i
 for m in groups:
  if not (store/(n+'.'+m+'.json')).exists():continue
  z=result(f,m);a=z['reopen']
  if m=='mixed':
   assert z['description']['texts'][0].startswith('Copy 71. ') and z['notes']['texts'][1].startswith('Notes 82. ')
   moved=abs(z['fold']['angles'][i]-z['start']['angles'][i])>2
   assert moved,(n,'mixed grip')
   r['clickSentMixed']=z['send']['sent']==1
   r.update(description=a['texts'][0]==z['description']['texts'][0],notes=a['texts'][1]==z['notes']['texts'][1],pose=a['angles']==z['fold']['angles'],sent=z['thread']['sent']==1)
   r['allFour']=all(r[k] for k in ['description','notes','pose','sent','clickSentMixed'])
  if m=='draft':
   r['inherited']=not z.get('unavailable')
   if not r['inherited']:continue
   r['clickSentDraft']=z['sent']['sent']==1
   if not r['clickSentDraft']:
    r['wholeChat']=False
    continue
   r.update(firstCleared=z['return']['texts'][2]=='',firstSawMessage=z['return']['sent']==1,clean=z['later']['texts'][2]=='Next 95',once=a['sent']==1)
   r['resurfaced']=any('Order 84' in z[k]['texts'][2] for k in ['undo','again','redo','reopen'])
   r['undoRedo']=r['clean'] and all(z[k]['texts'][2]=='' for k in ['undo','again']) and z['redo']['texts'][2]=='Next 95'
   r['keptNew']=a['texts'][2]=='Next 95'
   r['wholeChat']=all(r[k] for k in ['firstCleared','firstSawMessage','once','undoRedo','keptNew'])
  if m=='fold':
   start=z['start']['angles'];both=start.copy();both[i]=z['left']['angles'][i];both[j]=z['right']['angles'][j];undone=both.copy();undone[i]=start[i]
   assert all(abs(x-y)>2 for x,y in zip(start,both)),(n,'grip',start,both)
   r.update(otherSawFirst=z['before']['angles'][i]==both[i],firstSawBoth=z['return']['angles']==both,localUndo=z['undo']['angles']==undone,redoBoth=z['redo']['angles']==both,reopenBoth=a['angles']==both)
   r['wholePose']=all(r[k] for k in ['firstSawBoth','localUndo','redoBoth','reopenBoth'])
 return r
if __name__=='__main__':
 rows=[grade(n) for n in cfg]
 with open('summary.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
 for r in rows:print(r['app'],len(r),[k for k,v in r.items() if v is False and k!='resurfaced'])






