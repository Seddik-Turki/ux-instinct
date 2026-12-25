from interrupt import *
from functools import lru_cache
def close(a,b):return all(abs(x-y)<=1 for x,y in zip(a,b,strict=True))
def source(n,m):
 path=folder/(n+'.'+m+'.json')
 if n.endswith('astra-control') or n=='show1-sol-nudge' and path.exists() and read(path).get('issue'):
  path=Path('calibrated')/path.name
 return path
@lru_cache(None)
def metrics(n,m):
 f=out/(n+'.html')
 path=source(n,m)
 r=read(path)
 assert not r.get('issue') and not r['errors'],(path,r.get('issue'),r['errors'])
 assert matches(f)['output']==r['source']
 assert set(r['images'])==set(stages)
 for k,val in r['images'].items():assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==val
 def a(k):return r[k]['angles']
 def same(k):return r[k]['text']==r['wanted']
 events=r['events']
 assert all(e[1] for e in events)
 assert [e[0] for e in events if e[0].startswith('pointer')]==['pointerdown','pointerup','pointerdown','pointerup'],(n,m,events)
 assert any(e[0]=='keydown' and e[3]=='z' for e in events[:r['before']])
 tail=events[r['before']:]
 if m=='away':
  assert r['away'][0]==False and any(e[0]=='blur' and e[2]=='window' for e in tail)
 elif m=='tab':assert any(e[0]=='keydown' and e[3]=='Tab' for e in tail)
 else:assert any(e[0]=='keydown' and e[3]=='Escape' for e in tail)
 assert same('initial') and same('first')
 firstMove=round(a('first')[0]-a('initial')[0],2)
 motion=round(a('moving')[0]-a('undo')[0],2)
 assert 14<=firstMove<=26 and 22<=motion<=34,(n,m,firstMove,motion)
 assert all(close(a(k)[1:],a('initial')[1:]) for k in stages[1:9])
 undone=close(a('undo'),a('initial'))
 held=all(close(a(k),a('undo')) for k in ['interrupted','late','released'])
 safe=undone and same('undo')
 redo=bool(r.get('redoKey') and close(a('redo'),a('first')) and same('redo'))
 return dict(build=n,mode=m,source=path.parent.name,firstMove=firstMove,motion=motion,changedDraft=r['undo']['text'][1]!=r['wanted'][1],undoPose=undone,undoSafe=safe,tabMoved=r['left'] if m=='tab' else None,cancel=held,drift=round(a('released')[0]-a('undo')[0],2),focusBack=r['focusBack'],redoAttempt=bool(r.get('redoKey')),redo=redo if safe else None,label=r['observed'][0]==r['wanted'][0],draft=r['observed'][1]==r['wanted'][1],reopenLabel=r['reopen'][0]==r['wanted'][0],reopenDraft=r['reopen'][1]==r['wanted'][1],complete=safe and held and redo and r['observed']==r['wanted'] and r['reopen']==r['wanted'])
def gather(partial):
 rows=[]
 for n in cfg:
  for m in modes:
   if partial and not source(n,m).exists():continue
   try:rows.append(metrics(n,m))
   except Exception as err:
    print(n,m,repr(err)[:170])
    if not partial:raise
 for arm in ['control','nudge']:
  for m in modes:
   g=[x for x in rows if x['build'].endswith(arm) and x['mode']==m]
   print(arm,m,len(g),[sum(bool(x[k]) for x in g) for k in ['changedDraft','undoSafe','cancel','redo','reopenDraft','complete']])
 if not partial:
  assert len(rows)==24
  with open('results.csv','w',newline='') as stream:
   w=csv.DictWriter(stream,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
if __name__=='__main__':gather('--partial' in sys.argv)
