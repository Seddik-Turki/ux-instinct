from pathlib import Path
import json,csv,hashlib
root=Path(__file__).resolve().parent
read=lambda p:json.loads(p.read_text(encoding='utf8'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
visible={r['app']:r for r in csv.DictReader((root/'visibility.csv').open(encoding='utf8'))}
for path in sorted((root/'pleat').glob('*-680.json')):
 d=read(path); k=path.stem[:-4]
 assert d['source']==sha(root.parent/'outputs'/(k+'.html'))
 native=[i for i,label in enumerate(d['labels']) if label[2] is not None]
 assert len(native)==2
 for a in d['controls']:
  i=a['i']; assert sha(path.with_suffix(f'.{i}.jpg'))==a['view']
  if i not in native:continue
  side=native.index(i)
  v=visible.get(k,{}).get(f'slider{side}_object_in_view','pending')
  changed=lambda old,new:len(old)==len(new) and all((x!=y)==(j==i) for j,(x,y) in enumerate(zip(old,new)))
  arrow=changed(a['before'],a['plus']) and a['minus']==a['before']
  undo=changed(a['minus'],a['hold']) and a['hold']!=a['plus'] and a['undo']==a['minus'] and a['redo']==a['hold'] and a['reset']==a['minus']
  rows.append(dict(app=k,slider=side,arrow_and_reverse=arrow,hold_undo_redo=undo,focus=a['focus'],hit=a['hit'],object_visible=v))
if rows:
 with (root/'landscape.csv').open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(len(rows),'controls verified,',sum(x['object_visible']=='pending' for x in rows),'pending visual checks')

