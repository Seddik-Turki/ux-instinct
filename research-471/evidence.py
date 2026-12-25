from trial import *
import csv
def options():
 return ''.join('<optgroup label="'+title+'">'+''.join(f'<option value="{m}.{k}">{desc}</option>' for k,desc in stages.items())+'</optgroup>' for m,title in scenarios.items())
def inspect_case(f,m,i=1):
 n=f.stem
 path=folder/f'{n}.{m}.{i}.json'
 r=read(path)
 assert (r['source'],r['mode'],r['run'],r['hidden'])==(matches(f)['output'],m,i,True)
 assert not r['errors'] or (n=='show1-sol-prior' and set(r['errors'])=={"Cannot read properties of null (reading 'type')"}),r['errors']
 orig=r['start']['text'];dest='x'+orig[2:]
 assert len(orig)>2 and r['select']['text']==orig
 pics={}
 for k in stages:
  a=r[k];p=path.with_suffix('.'+k+'.jpg')
  assert not a['hidden'] and a['visible'] and sha(p.read_bytes())==a['image']
  active,start,end=a['selection']
  if k in ['away','draft']:
   cap=('Draft present' if marker in a['text'] else 'Draft absent')+f" · Sent {a['sent']}"
  else:
   cap=('Editor focused' if active else 'Editor unfocused')+(' · No active range · ' if start==None else f' · Range {start}–{end} · ')+('Original' if a['text']==orig else 'First two replaced' if a['text']==dest else 'Other text')
  pics[m+'.'+k]=p,cap
 assert (marker in r['away']['text'])==(m=='chat') and not r['away']['sent']
 result=dict(app=n,arm=matches(f)['arm'],mode=m,run=i,selected=None if None in r['select']['selection'] else r['select']['selection']==[True,0,2],resume=None if None in r['resume']['selection'] else r['resume']['selection']==[True,0,2] and r['resume']['text']==orig,typed=r['type']['text']==dest,undo=r['undo']['text']==orig,redo=r['redo']['text']==dest,plan=r['plan']['text']==dest,draft=r['draft']['text']==r['away']['text'] and not r['draft']['sent'],errors=len(r['errors']))
 return pics,result
def use_run(f,m):
 return 2 if None in read(folder/f'{f.stem}.{m}.1.json')['select']['selection'] else 1
def pair(f,broken):
 return {k:v for m in scenarios for k,v in inspect_case(f,m,use_run(f,m))[0].items()}
if __name__=='__main__':
 rows=[]
 for p in sorted(folder.glob('*.json')):
  n,m,i,_=p.name.split('.')
  row=inspect_case(out/(n+'.html'),m,int(i))[1]
  rows.append(row)
  print(n,m,i,*[int(v) if v!=None else "?" for v in list(row.values())[4:]])
 with open('metrics.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
