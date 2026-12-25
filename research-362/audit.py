from handoff_gallery import *
assert len(cfg)==8
for arm in ['control','nudge']:
 rows=[]
 for n in cfg:
  if n.endswith(arm):
   describe(out/(n+'.html'))
   v=read(lab/(n+'.json'))
   rows.append(v)
   if '--live' in sys.argv:
    live=read(lab/(n+'.linked'))
    assert not live.get('issue') and live['diffs']==[], (n,live)
 assert len(rows)==4
 print(arm,{k:sum(r[k] for r in rows) for k in ['cleared','updated','preserved','stale','lost']})
if '--live' in sys.argv:
 for label,num in [('allFull',8),('fullscreen-check-362',4),('tabChecks',8)]:assert len(read(lab/(label+'.json')))==num
 assert read(lab/'steps_check.json')['captures']==80
 print('Verified 8 linked handoffs, 8 fullscreen and new tab previews, 80 replay checks')
