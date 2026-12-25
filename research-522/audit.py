from pathlib import Path
import json,sqlite3
read=lambda p:json.loads(p.read_text())
for kind in ('base','final'):
 items=[read(p) for p in Path('.').glob(kind+'-show*.json')]
 assert len(items)==12
 controls=[v for r in items for v in r['rows']]
 print(kind,len(items),'visible',sum(v['stage']['y']>=0 and v['stage']['y']+v['stage']['height']<=360 and v['hit'] for v in controls),'drag',sum(x['drag'][1]!=x['start'] and x['delta']==0 and x['portrait']==x['drag'][1] for x in items))
 for x in items:
  if x['drag'][1]==x['start'] or x['delta']!=0 or x['portrait']!=x['drag'][1]:print(x['source'][:8],x['drag'],x['start'],x['delta'],x['portrait'])
db=sqlite3.connect("file:../review-hub/private/votes.sqlite3?mode=ro",uri=True)
print('submissions',db.execute("select gallery,count(*),sum(json_array_length(payload,'$.votes')) from ballots where gallery in ('518/Review','519/Review','522/Review') group by gallery").fetchall())
db.close()
