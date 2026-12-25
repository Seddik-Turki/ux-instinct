from evidence import *
import csv
def audit(n,m):
 r=load_record(n,m)
 ev=r['events']
 x,y,dx,dy=r['spec']
 first=next(i for i,e in enumerate(ev) if e[0]=='pointerdown')
 esc=next(i for i,e in enumerate(ev) if e[0]=='keydown' and e[5]=='Escape')
 up=next(i for i,e in enumerate(ev) if e[0]=='pointerup')
 assert first<esc<up
 before=[e for e in ev[first:esc] if e[0]=='pointermove' and e[1] and e[4]==1]
 pivot=next(j for j,e in enumerate(before) if e[2:4]==[x+dx,y+dy])
 move=before[pivot+1]
 assert abs(move[2]-x-dx)+abs(move[3]-y-dy)==1
 assert move[6]==r['hold']['width']
 assert [e[7] for e in ev[first:esc] if e[0]=='wheel' and e[1]]==([120] if m=='wheel' else [])
 assert any(e[0]=='pointermove' and e[4]==1 for e in ev[esc:up])
 return grade(n,m)
def compare(n):
 a,b=[audit(n,m) for m in methods]
 data=[load_record(n,m) for m in methods]
 comparable=all(d['drag']['angles']==data[0]['drag']['angles'] and d['start']['angles']==data[0]['start']['angles'] for d in data) and a['moved'] and b['moved']
 return dict(app=n,arm=b['arm'],matched=comparable,steady=a['drift'],scroll=data[1]['hold']['scroll']-data[1]['drag']['scroll'],wheel=b['drift'],addedJump=comparable and b['jump'] and not a['jump'],cancelOnWheel=b['snapback'],responsive=b['responsive'],other=b['other'],cleanSteady=a['clean'],cleanWheel=b['clean'])
if __name__=='__main__':
 rows=[]
 for n in cfg:
  if not all((base/(n+'.'+m+'.json')).exists() for m in methods):continue
  rows.append(compare(n))
 if rows:
  with (base/'metrics.csv').open('w',newline='') as f:
   w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
  print((base/'metrics.csv').read_text())

