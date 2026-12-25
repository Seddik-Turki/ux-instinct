from check import *
prior=root.parent/'research-370'
report=root/'limits'
stages=['start','grab','out','reverse','return','release']
def result(f,over):
 old=f.parent.parent==prior
 prefix='old-' if old else ''
 source=report/(prefix+f.stem+'.'+str(over)+'.json')
 r=read(source)
 assert not r.get('issue') and not r['errors'],(f,over,r.get('issue'),r.get('errors'))
 assert r['source']==matches(f)['output'] and r['beyond']==over
 assert all(e[1] for e in r['events']) and r['events'][-1][2:]==r['events'][-2][2:]==r['grip']
 assert 19<=r['start'][0]<=41
 return r
def samples(f):
 old=f.parent.parent==prior
 c=read(f.parent.parent/'selectors.json')[f.stem]
 stamp=('old-' if old else '')+f.stem
 if c.get('broken') or c.get('noPlan'):
  return {k:(f.with_suffix('.1280.jpg'),'Plan view unavailable. Showing the initial screen.') for k in stages}
 r=result(f,24)
 return {k:(report/(stamp+'.'+k+'.jpg'),'Cobalt '+str(int(r[k][0]))+'° · Oak '+str(int(r[k][1]))+'° · Moss '+str(int(r[k][2]))+'°') for k in stages}
def gather():
 for path,digest in read(root/'baseline.json').items():
  assert sha((out/path).read_bytes())==digest==sha((prior/'outputs'/path).read_bytes()),path
 rows=[]
 for tag,d,arm in [('alone',root,'control'),('2.17.93',prior,'nudge'),('2.17.94',root,'nudge')]:
  for i in (1,2):
   for m in ('astra','sol'):
    f=d/'outputs'/f'show{i}-{m}-{arm}.html'
    c=read(d/'selectors.json')[f.stem]
    meta=matches(f)
    assert meta['hint']==('' if arm=='control' else get(d/'revised.txt').strip())
    unavailable=c.get('broken') or ('Plan unavailable' if c.get('noPlan') else '')
    for amount in (0,12,24):
     row=dict(group=tag,name=f.stem,travel=amount,unavailable=unavailable)
     if not unavailable:
      r=result(f,amount)
      row.update({k:r[k][0] for k in stages})
      row.update({k:r[k] for k in ['error','reached','quiet','passed']})
     rows.append(row)
  for amount in [0,12,24]:
   q=[x for x in rows if x['group']==tag and x['travel']==amount and not x['unavailable']]
   print(tag,amount,len(q),'reached',sum(x['reached'] for x in q),'passed',sum(x['passed'] for x in q),'errors',[x['error'] for x in q])
 with open(report/'summary.csv','w',newline='') as stream:
  writer=csv.DictWriter(stream,fieldnames=list(dict.fromkeys(k for x in rows for k in x)))
  writer.writeheader();writer.writerows(rows)
if __name__=='__main__':gather()
