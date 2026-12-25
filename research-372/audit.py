from split_gallery import *
rows=[]
for n in cfg:
 describe(out/(n+'.html'))
 d=read(lab/(n+'.json'))
 assert d['setup'] and d['back']==d['typed']
 assert d['undoNote']==(d['undo']==[d['initial'][0],d['typed'][1]])
 assert d['otherSafe']==all(d[k]==d['other'] for k in ['check','again'])
 rows.append((n,d))
assert len(rows)==8
for arm in ['control','nudge']:
 print(arm,{k:sum(d[k] for n,d in rows if n.endswith(arm)) for k in ['undoNote','draftSafe','otherSafe','redoNote','stored','ok']})
if '--live' in sys.argv:
 assert read(lab/'steps_check.json')['captures']==128
 for k,num in [('allFull',8),('tabChecks',8),('fullscreen-check-372',4)]:assert len(read(lab/(k+'.json')))==num
 print('All replay, independent tab and fullscreen checks passed')
