from probe import *
def score(n):
 f=out/(n+'.html');meta=matches(f)
 row=dict(app=n,arm=meta['arm'],length=len(meta['hint']))
 for m in list(groups)[1:]:
  path=dest/(n+'.'+m+'.json')
  if not path.exists():continue
  d=read(path)
  assert not d['errors'] and d['source']==meta['output']
  v={k:d[k]['values'] for k in groups[m]}
  for k in v:assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==d[k]['sha']
  if m in ['intro','cross']:
   expected=d['expected'];start=v[groups[m][0]]
   row[m+'Start']=expected==start
   row[m+'Undo']=v['undo']==[d['initial'][0],*expected[1:]] and expected==start
   row[m+'Chat']=v['undo'][2]==expected[2]
   row[m+'Restored']=v['redo']==expected
  elif m=='stories':
   def want(key,i):
    a,b,c=d[key];return [f'Studio {i}. '+a,f'Cue {i}. '+b,f'Line {i} ready.'+c]
   a,b=want('initial',71),want('otherInitial',89)
   row['storiesStart']=v['first']==a and v['second']==b
   row['switch']=v['return']==a
   row['reports']=all(v[k][:2]==a[:2] for k in ['reopen','final']) and v['other'][:2]==b[:2]
   row['close']=v['reopen'][2]=='Now. '+a[2]
   row['other']=v['other'][2]==b[2]
   row['send']=all(d[k]['log'].count(d['sending'].strip())==1 and v[k][2]=='' for k in ['sent','final']) and d['sending'].strip() not in d['other']['log']
  else:
   text='Test the hinge.'
   row['shared']=v['draft'][2]==v['peer'][2]==text
   row['delivery']=all(d[k]['log'].count(text)==1 and not v[k][2] for k in ['send','reload'])
   row['remote']=d['back']['log'].count(text)==1 and not v['back'][2] and row['shared']
 return row
rows=[score(n) for n in cfg]
with open('audit.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
for r in rows:print(r['app'],len(r),[k for k,x in r.items() if x is False])

