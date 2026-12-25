from check import *
import statistics
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
rows=[]
for k,m,arm in plan:
 f=out/(k+'-'+m.split('-')[-1]+'-'+arm+'.html')
 if '--partial' in sys.argv and not f.with_suffix('.button').exists():continue
 md=matches(f)
 assert md['hint']==('' if arm=='control' else get(root/'revised.txt').strip())
 assert md['model']==m and not md['traces']
 if arm=='control' and root.name=='research-350':
  assert sha(f.read_bytes())==sha((root.parent/'research-341'/'outputs'/f.name).read_bytes())
 r=result(f)
 r['button']=readv(f,'button')['sent']
 r['enter']=readv(f,'enter')['sent']
 for kind in ['keys','browser']:
  history=readv(f,kind)
  for item in ['retired','nextDraft','briefSafe','undoBrief','all']:r[kind+item]=history[item]
 for fieldName in ['note','chat']:
  closing=readv(f,'close-'+fieldName)
  r['instant'+fieldName]=closing['exact']
  r['stale'+fieldName]=closing['stale']
 remote=readv(f,'remote')
 r.update(uniqueIDs=not any(remote['duplicates']),shared=remote['shared'],remoteSent=remote['sent'],sync=remote['sync'],remoteUndo=remote['safe'],remoteReopen=remote['reopen'])
 if r['runs']:
  focus=readv(f,'interrupt')
  r.update(tabLeft=focus['left'],tabMoved=focus['moved'],tabCancel=focus['cancel'],tabRedo=focus['redoOK'],tabPersist=focus['persist'])
  key=readv(f,'arrow')
  r.update(step=key['step'],arrows=key['step']>0 and key['neighbors'],grouped=key['grouped'],typing=key['typing'])
  o=readv(f,'oblique')
  r.update(orbit=o['pass'],outward=o['movement'],back=o['returnError'])
  t=readv(f,'seam');z=readv(f,'short')
  assert len(t['trace'])==97
  r['sweep']=t['fixed'] and t['uniform']
  r['net']=round(t['net'],1)
  r['short']=z['grip'] and not z['wide']
  assert all(x.get('linearity',0)>.75 for x in [readv(f,'turn')[tag]['blue'] or {} for tag in ['top','turn','drop']]),f
  assert abs(r['degrees']-r['visual'])<=5
  r['smallStep']=r['resize']<=3 and r['release']<=1
 else:
  assert '3D viewer could not start' in readv(f,'1280')['text'] or 'requires WebGL' in readv(f,'1280')['text']
 for width in [320,390,600,768,1280]:
  sample=readv(f,str(width))
  r['fit'+str(width)]=not (sample['layout']['hits'] or sample['layout']['overflow'])
 rows.append(r)
for arm in ['control','nudge']:
 g=[x for x in rows if x['build'].endswith(arm)]
 if not g:continue
 print(arm,len(g),statistics.mean(r['tokens'] for r in g),{k:sum(bool(x.get(k)) for x in g) for k in ['instantnote','instantchat','tabCancel','tabRedo','remoteReopen','uniqueIDs','arrows','grouped','typing','orbit','keysall','browserall','runs','sweep','undo','redo','cancel','cancelReload','smallStep','short','undoText','doc','chat','button','enter','fit320','fit390','fit1280']},[x.get('resize') for x in g])
if '--partial' not in sys.argv:
 assert len(rows)==8
 with open('audit.csv','w',newline='') as stream:
  w=csv.DictWriter(stream,fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
  w.writeheader();w.writerows(rows)
 if '--live' in sys.argv:
  assert read(root/'steps_check.json')['captures']==656
  assert len(read(root/'tabChecks.json'))==8
  assert len(read(root/('fullscreen-check-'+root.name.split('-')[-1]+'.json')))==4
  print('Gallery evidence passed')
