from close_trial import *
import csv,statistics
steps={'before':'First edit','first':'Reopen','second':'Open again'}
def seq():
 for field,title in [('label','Proposal'),('chat','Chat')]:
  for i in [1,2]:
   for mode,lbl in [('now','Close now'),('later','Wait 1.2 s')]:
    yield field,mode,i,f'{title} · {lbl} · {i}'
def options():
 return ''.join('<optgroup label="'+title+'">'+''.join(f'<option value="{k}.{m}.{i}.{step}">{label}</option>' for step,label in steps.items())+'</optgroup>' for k,m,i,title in seq())
def kept(s):return s.startswith('Final 92. Base 81.') and s.count('Final 92.')==s.count('Base 81.')==1
def load(n,k,m,i):
 p=folder/f'{n}.{k}.{m}.{i}.json'
 r=read(p)
 assert not r['errors'] and r['source']==matches(out/(n+'.html'))['output']
 assert (r['app'],r['field'],r['mode'],r['run'])==(n,k,m,i)
 assert r['events'][0]['trusted'] and r['events'][0]['data']=='Final 92. ' and r['events'][0]['value'].startswith('Final 92. Base 81.')
 assert (r['waitMs']>=1190 if m=='later' else r['waitMs']<100)
 for step in steps:assert sha(p.with_suffix('.'+step+'.jpg').read_bytes())==r[step]['image']
 return r
def pair(f,broken):
 n=f.stem;res={}
 for k,m,i,title in seq():
  skip=broken or (k=='chat' and cfg[n].get('blockedChat'))
  if not skip:r=load(n,k,m,i)
  for step in steps:
   key=f'{k}.{m}.{i}.{step}'
   if skip:res[key]=None,('The app did not start.' if broken else 'The chat panel stayed hidden.')
   else:
    v=r[step]['text']
    caption='Base 81 entered. Next input before closing was Final 92.' if step=='before' else ('Final 92 and Base 81 both present.' if kept(v) else 'Only Base 81 survived.' if 'Base 81.' in v and 'Final 92.' not in v else 'Neither edit survived.' if all(t not in v for t in ['Base 81.','Final 92.']) else 'Check the visible text and order.')
    res[key]=folder/(n+'.'+key+'.jpg'),caption
 return res
def grade():
 rows=[]
 for n in cfg:
  for k,m,i,title in seq():
   if k=='chat' and cfg[n].get('blockedChat'):continue
   if not (folder/f'{n}.{k}.{m}.{i}.json').exists():continue
   r=load(n,k,m,i)
   rows.append(dict(app=n,arm=n.split('-')[-1],field=k,run=i,method=m,wait=r['waitMs'],inputMs=r['inputMs'],totalMs=r['totalMs'],first=kept(r['first']['text']),second=kept(r['second']['text']),complete=all(kept(r[t]['text']) for t in ['first','second'])))
 if rows:
  with (base/'metrics.csv').open('w',newline='') as f:
   w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
  print('trials',len(rows))
  for k in ['label','chat']:
   for arm in ['control','prior','nudge']:
    a={(r['app'],r['run'],r['method']):r['complete'] for r in rows if r['field']==k and r['arm']==arm}
    pairs=[(a[n,i,'now'],a[n,i,'later']) for n,i,m in a if m=='now' and (n,i,'later') in a]
    print(k,arm,len(pairs),'both, later only, now only, neither',[pairs.count(p) for p in [(True,True),(False,True),(True,False),(False,False)]])
if __name__=='__main__':grade()
