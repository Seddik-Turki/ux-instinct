from pathlib import Path
import json,sys,hashlib
here=Path(__file__).resolve().parent
base=here.parent/'research-39'/'release' if len(sys.argv)==1 else here/'release'
sys.path.insert(0,str(base/'package'))
import route
rows=[]
for expected,brief in json.loads((here/'holdout.json').read_text(encoding='utf8')):
 ids,body=route.select(brief)
 positive=not expected.startswith('!')
 good=(expected.lstrip('!') in ids)==positive
 assert len(body)<=1450
 rows.append(dict(expected=expected,prompt=brief,ids=ids,size=len(body),pass_case=good))
 if not good:print(len(rows),expected,ids)
print(sum(r['pass_case'] for r in rows),len(rows))
name='holdout-before' if len(sys.argv)==1 else 'holdout-after'
result=dict(briefs=hashlib.sha256((here/'holdout.json').read_bytes()).hexdigest(),rows=rows)
(here/(name+'.json')).write_text(json.dumps(result,indent=2))
