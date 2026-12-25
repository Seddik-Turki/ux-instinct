from trial import *
def options():
 return ''.join('<optgroup label="'+title+'">'+''.join(f'<option value="{m}.{k}">{desc}</option>' for k,desc in stages.items())+'</optgroup>' for m,title in modes.items())
def inspect_case(n,m,i=1):
 path=folder/f'{n}.{m}.{i}.json';r=read(path)
 assert (r['source'],r['mode'],r['run'],r['hidden'])==(matches(source(n))['output'],m,i,True)
 assert r['draft']['text']==first and r['draft']['sent']==0 and r['draft']['active'],path
 shared=r['shared']['text']==first
 sent=r['attempt'] and r['send']['sent']==1
 assert not r['attempt'] or shared
 pics={}
 for k in stages:
  p=path.with_suffix('.'+k+'.jpg')
  if k not in r:
   assert k in ['next','undo','again','redo'] and not sent
   pics[m+'.'+k]=None,'Skipped · No confirmed send from tab 2'
   continue
  a=r[k];assert a['visible'] and not a['hidden'] and sha(p.read_bytes())==a['image']
  value={first:'original draft',second:'next draft','':'empty'}.get(a['text'],'contains original' if first in a['text'] else 'other text')
  cap=f"Sent copies {a['sent']} · Composer {value} · "+('Focused' if a['active'] else 'Unfocused')
  if k=='send' and not r['attempt']:cap+=' · Send skipped'
  pics[m+'.'+k]=p,cap
 result=dict(app=n,arm=matches(source(n))['arm'],mode=m,run=i,shared=shared,attempt=r['attempt'],sent=sent,errors=len(r['errors']))
 fields=['cleared','focused','typed','empty','redo','once','reopen','full']
 result.update(dict.fromkeys(fields))
 if sent:
  result.update(cleared=r['resume']['text']=='' and r['send']['text']=='',focused=r['resume']['active'],typed=r['next']['text']==second,empty=all(r[k]['text']=='' for k in ['undo','again']),redo=r['redo']['text']==second,once=all(r[k]['sent']==1 and not r[k]['other'] for k in list(stages)[2:]),reopen=r['reopen']['text']==second)
  result['full']=not result['errors'] and all(result[k] for k in ['cleared','typed','empty','redo','once','reopen'])
 return pics,result
def pair(n):return {k:v for m in modes for k,v in inspect_case(n,m)[0].items()}
if __name__=='__main__':
 rows=[]
 for p in sorted(folder.glob('*.json')):
  n,m,i,_=p.name.split('.')
  row=inspect_case(n,m,int(i))[1];rows.append(row)
  print(n,m,i,*['-' if v==None else int(v) for v in list(row.values())[4:]])
 with open('metrics.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
