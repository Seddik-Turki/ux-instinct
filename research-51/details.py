"""Keep case diagnostics separate from the predeclared scores."""
from review import *
import csv
def collect():
 with (root/'supplemental.csv').open('w',newline='',encoding='utf8') as f:
  wr=csv.writer(f)
  wr.writerow(['output','width','case','observation','value'])
  for a in read(root/'audit.json'):
   if not a['verified']:continue
   stem=Path(a['file']).stem
   for kind in ['actions','layout']:
    path=root/(stem+'-'+kind+'.json')
    if not path.exists():continue
    for w,row in read(path).items():
     for case,vals in (row if kind=='actions' else {'initial':row}).items():
      for k,v in (vals if isinstance(vals,dict) else {'result':vals}).items():
       if k in ('storage','success','html'):continue
       wr.writerow([stem,w.removeprefix(stem),case,k,json.dumps(v,ensure_ascii=False)[:450]])
if __name__=='__main__':collect()
