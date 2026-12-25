from check import *
import statistics
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
editor=root.name=='research-355'
def row(f):
 meta=matches(f)
 assert meta['valid'] and not meta['traces'] and meta['hint']==('' if meta['arm']=='control' else get(root/'revised.txt').strip())
 assert f.stem==meta['app']+'-'+meta['model'].split('-')[-1]+'-'+meta['arm']
 r=dict(build=f.stem,arm=meta['arm'],tokens=meta['usage'][0]['output_tokens'])
 for w in [320,390,600,768,1280]:
  layout=readv(f,str(w))['layout']
  r['fit'+str(w)]=not(layout['hits'] or layout['overflow'])
 t=readv(f,'test')
 h=readv(f,'recovery')
 r.update(undo=t['roundtrip'],cross=t['otherChanged'],prose=h['doc'],draft=h['draft'],click=readv(f,'button')['sent'],enter=readv(f,'enter')['sent'],post=t['once'] and t['cleared'] and t['remembered'])
 for k in ['note','chat']:r['instant'+k]=readv(f,'close-'+k)['exact']
 for k in ['keys','browser']:
  v=read(f.with_suffix('.'+k))
  assert v['source']==meta['output'] and not v['errors']
  if v.get('issue'):assert v['issue']=='delivery or brief edit failed',v['issue']
  r[k]=bool(v.get('all'))
 if editor:
  v=readv(f,'delivery')
  def pending(k):return bool(re.search(r'queued|pending|in outbox|waiting|unsent',json.dumps(v[k]['status']),re.I))
  r.update(single=v['single'],laterStayed=v['kept'],repeat=v['repeat'],queueCleared=pending('enqueued') and not pending('reconnect2'))
  selection=readv(f,'place')
  def scroll(k):
   x=selection[k]
   return max([item[1] for item in x['scroll']]+[x['outer']])
  initial=scroll('lineBefore')
  assert initial>100
  r.update(selection=selection['selection'],scroll=abs(scroll('lineReturn')-initial)<=35,place=selection['refocus'] and abs(scroll('lineFocus')-initial)<=35)
  x=readv(f,'switch')
  y=readv(f,'queue')
  r.update(separate=x['separate'],switch=x['switch'],twoStories=x['both'],offlineChanged=y['changed'],queued=y['accepted'],private=y['private'],remembered=y['remembered'],stayed=y['stayed'],later=y['later'],complete=y['complete'])
 else:
  r['scene']=not cfg[f.stem].get('broken')
  if r['scene']:
   def ang(v,key):return angles(f,v[key])
   t=readv(f,'turn');a=ang(t,'top');b=ang(t,'drop')
   for k in ['turn','cancel','resize']:
    x=readv(f,k)
    assert all(e[1] for e in x['events'])
    assert sum(e[0]=='pointerdown' for e in x['events'])==1
   moved=delta(b[0],a[0])
   r['degrees']=round(moved,2)
   r['picked']=delta(a[0],ang(t,'grab')[0])<=1
   r['isolated']=all(equal(a[1:],ang(t,k)[1:]) for k in ['grab','half','turn','drop'])
   r['tilt']=moved>3 and r['isolated'] and r['picked']
   r['arc']=r['tilt'] and abs(moved-32)<=5
   r['redo']=r['tilt'] and equal(ang(t,'undo'),a) and equal(ang(t,'redo'),b)
   c=readv(f,'cancel')
   r['cancel']=delta(ang(c,'turn')[0],a[0])>3 and all(equal(ang(c,k),a) for k in ['escape','drop','reload'])
   z=readv(f,'resize')
   r['tiny']=round(delta(ang(z,'turn')[0],ang(z,'tiny')[0]),2)
   r['resize']=delta(ang(z,'turn')[0],a[0])>3 and r['tiny']<=3 and delta(ang(z,'tiny')[0],ang(z,'drop')[0])<=1
   arrows=readv(f,'arrow')
   r['arrow']=arrows['step']>0 and arrows['neighbors']
   r['group']=arrows['grouped'] and r['arrow']
   r['caret']=arrows['typing']
   ob=readv(f,'oblique')
   r['orbit']=ob['orbited']
   r['returnGrip']=ob['pass']
 return r
rows=[]
for k,m,a in plan:
 f=out/(k+'-'+m.split('-')[-1]+'-'+a+'.html')
 if '--partial' in sys.argv and not f.with_suffix('.json').exists():continue
 try:
  assert matches(f)['model']==m
  r=row(f)
  assert len(describe(f))==(25 if editor else 27)
  rows.append(r)
 except Exception as e:
  print(f.name,str(e)[-155:])
  if '--partial' not in sys.argv:raise
for arm in ['control','nudge']:
 g=[x for x in rows if x['arm']==arm]
 if not g:continue
 print(arm,len(g),statistics.mean(r['tokens'] for r in g),{k:sum(bool(x.get(k)) for x in g) for k in dict.fromkeys(k for r in g for k,v in r.items() if type(v)==bool)})
if '--partial' not in sys.argv:
 assert len(rows)==8
 with open('audit.csv','w',newline='') as stream:
  w=csv.DictWriter(stream,fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
  w.writeheader();w.writerows(rows)
 if '--live' in sys.argv:
  assert read(root/'steps_check.json')['captures']==(400 if editor else 432)
  assert len(read(root/'tabChecks.json'))==8
  assert len(read(root/('fullscreen-check-'+root.name.split('-')[-1]+'.json')))==4
  print('Gallery evidence passed')
