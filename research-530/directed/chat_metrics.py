from pathlib import Path
import csv,json,hashlib
root=Path(__file__).resolve().parent
D=root/'selvedge'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def calculate(k):
 def get(kind):
  p=D/('530-'+k+'-'+kind+'.json')
  if not p.exists():return {}
  d=json.loads(p.read_text())
  assert sha(root.parent/'outputs'/(k+'.html'))==d['source']
  if 'issue' in d or d['errors']:return {}
  if kind=='resize':
   for i in range(4):assert sha(p.with_suffix('.'+str(i)+'.jpg'))==d[str(i)]['image']
  return d
 row={'app':k}
 a,b='Cue 8469','Cue 7591'
 sent=['',1,0]
 for kind in ['keyboard','outside','room','same','replace','retype','typing','insert','resize']:
  d=get(kind)
  if not d:continue
  if kind=='keyboard':row[kind]=d['sent']==sent
  if kind=='outside':row[kind]=d['sent']==[a,0,0]
  if kind=='room':row[kind]=d['Fittings']=='' and d['Alterations']==a
  if kind in ['typing','insert']:
   row[kind]=d['sent']==sent and d['history']==[b,'','',b,b]
  if kind in ['same','replace','retype']:
   target=b if kind=='replace' else a
   if d['shared']!=a or not d['hidden'] or d['before']!=target or (kind=='retype' and d['intermediate']!=b):continue
   after=sent if kind=='same' else [target,0,0]
   row[kind]=d['after']==d['reopen']==after
  if kind=='resize':
   row['draft']=all(d[str(i)]['same'] for i in range(4))
   row['send_single']=d['sent']==[True,1]
   row['hit_nine']=d['2']['reachable']
   row['landscape_focus']=d['2']['focus']
 return row
rows=[calculate(p.stem) for p in sorted((root.parent/'outputs').glob('wardrobe-*.html'))]
with (root/'chat.csv').open('w',encoding='utf8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['app','keyboard','outside','room','same','replace','retype','typing','insert','draft','send_single','hit_nine','landscape_focus'])
 w.writeheader();w.writerows(rows)
print(len(rows),'chat builds')

