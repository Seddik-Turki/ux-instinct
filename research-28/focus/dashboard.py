from pathlib import Path
import json,statistics
root=Path(__file__).resolve().parent.parent
rows=[]
labels={'chat':'Blue Hour','doc':'Margin','parts':'Alloy','resume':'Plotline'}
for path,version in [('revision','2.8.1'),('focus','2.8.2'),('cross','2.8.2')]:
 data=json.loads((root/path/'drift.json').read_text())
 values={r['image']:r['percent'] for r in data}
 for name in sorted({k.split('-control')[0] for k in values if '-control' in k}):
  model=json.loads((root/path/'pilot'/(name+'-skill.json')).read_text())['model']
  rows.append(dict(app=labels[name.split('-')[0]],model=model,version=version,trial=path+'-'+name,data={str(w):[values[name+'-'+arm+str(w)+'.png'] for arm in ['control','skill']] for w in [1280,390]}))
assert len(rows)==10
for w in ['1280','390']:
 print(w, sum(r['data'][w][1]<r['data'][w][0] for r in rows),[statistics.median(r['data'][w][i] for r in rows) for i in (0,1)])
(root/'Changes.html').write_text((root/'focus/changes.template.html').read_text(encoding='utf8').replace('__ROWS__',json.dumps(rows)),encoding='utf8')
(root/'focus/drift-summary.json').write_text(json.dumps(rows,indent=2))
