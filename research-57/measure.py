from pathlib import Path
import json,csv,sys,importlib.util,hashlib
root=Path(__file__).resolve().parent
def load(n):
 path=root.parent/f'research-{n}/release/package/route.py'
 spec=importlib.util.spec_from_file_location('router'+str(n),path)
 module=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(module)
 return module
def run(n,file):
 module=load(n)
 rows=[]
 for i,(key,brief) in enumerate(json.loads(file.read_text(encoding='utf8')),1):
  ids,text=module.select(brief)
  assert len(text)<=1450 and len(ids)<=4
  ok=(key.lstrip('!') in ids)==(not key.startswith('!'))
  rows.append([i,key,ok,len(text),','.join(ids),brief])
  if not ok:print(n,i,key,ids)
 with (root/(file.stem+'-'+str(n)+'.csv')).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f)
  w.writerow(['case','expectation','met','chars','ids','brief'])
  w.writerows(rows)
 print(n,[(sum(r[2] for r in rows if r[1].startswith('!')==neg),sum(1 for r in rows if r[1].startswith('!')==neg)) for neg in (False,True)])
if __name__=='__main__':
 for n in sys.argv[1:]:run(int(n),root/'briefs.json')
