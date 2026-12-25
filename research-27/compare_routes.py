"""Development prompts, never a blind benchmark. Compare both frozen routers."""
import importlib.util,json,sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'release'))
from test_analytics import cases,skips
def load(folder):
    path=folder/'release/package/route.py'
    spec=importlib.util.spec_from_file_location('selector',path)
    r=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    return r

old=load(root.parent/'evidence-first')
new=load(root)
records=[]
for label,items in [('positive',cases),('negative',skips)]:
    for item in items:
        q,topic=item[:2]
        record=dict(prompt=q,expected=topic,kind=label)
        for version,r in [('2.6',old),('2.7',new)]:
            ids,body=r.select(q)
            ok=topic in ids and item[2] in body if label=='positive' else topic not in ids
            record[version]=dict(ids=ids,characters=len(body),passed=ok)
        records.append(record)
for version in ['2.6','2.7']:
    for kind in ['positive','negative']:
        part=[x[version] for x in records if x['kind']==kind]
        print(version,kind,sum(x['passed'] for x in part),'/',len(part),'max',max(x['characters'] for x in part))
old_requests=json.loads((root.parent/'evidence-first/release/requests.json').read_bytes())
assert all(k in new.select(q)[0] for k,q in old_requests.items())
print('Earlier canonical topic coverage',len(old_requests))
(root/'comparison.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf8')
