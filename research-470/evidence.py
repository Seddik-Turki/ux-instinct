from trial import *
import csv
def options():
 return ''.join('<optgroup label="'+title+'">'+''.join(f'<option value="{m}.{k}">{desc}</option>' for k,desc in stages.items())+'</optgroup>' for m,title in scenarios.items())
def inspect_case(f,m,i=1):
 n=f.stem
 path=folder/f'{n}.{m}.{i}.json'
 r=read(path)
 assert (r['source'],r['mode'],r['run'],r['spec'])==(matches(f)['output'],m,i,grips[n]['first'])
 assert not r['errors'] or (n=='show1-sol-prior' and set(r['errors'])=={"Cannot read properties of null (reading 'type')"})
 events=iter(r['events'])
 for kind,h,b in [('pointerdown',False,1),('pointermove',False,1),('visibilitychange',True,None),('visibilitychange',False,None),('pointermove',False,1),('pointerup',False,0)]:
  assert any(ev[:4]==[kind,True,h,b] for ev in events),(path,kind)
 pics={}
 for k in stages:
  a=r[k];p=path.with_suffix('.'+k+'.jpg')
  assert not a['hidden'] and sha(p.read_bytes())==a['image']
  x,y=a['angles'];cap=f'Left {x:g}° · Right {y:g}°'
  if 'field' in a:
   t=a['field'];assert a['visible'],(path,k)
   cap+=' · '+dict(chat='Draft',label='Plan edit',essay='Rigging note')[t]+(' present' if markers[t] in a['text'] else ' absent')
   if t=='chat':cap+=f" · Sent {a['sent']}"
  pics[m+'.'+k]=p,cap
 assert markers['chat'] in r['draft']['text'] and not r['draft']['sent'] and markers['essay'] in r['remote']['text']
 start=r['start']['angles']
 drag=r['hold']['angles'][0]!=start[0] and not cfg[n].get('renderFailed')
 stable=all(r[k]['angles'][1]==start[1] for k in stages)
 restored=stable and all(r[k]['angles']==start for k in ['resume','late','action','essay','label','chat'])
 plan=lambda k:markers['label'] in r[k]['text'] if m=='edit' else r[k]['text']==r['start']['text']
 result=dict(app=n,arm=matches(f)['arm'],mode=m,run=i,drag=bool(drag),stable=stable,restored=restored if drag else None,note=markers['essay'] in r['essay']['text'],typed=plan('action'),plan=plan('label'),draft=markers['chat'] in r['chat']['text'] and not r['chat']['sent'],errors=len(r['errors']))
 return pics,result
def pair(f,broken):
 return {k:v for m in scenarios for k,v in inspect_case(f,m)[0].items()}
if __name__=='__main__':
 rows=[]
 for p in sorted(folder.glob('*.json')):
  n,m,i,_=p.name.split('.')
  row=inspect_case(out/(n+'.html'),m,int(i))[1]
  rows.append(row)
  print(n,m,i,*[int(v) if v!=None else '-' for v in list(row.values())[4:]])
 with open('metrics.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
