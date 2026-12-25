from pathlib import Path
import json
s=Path('Review.html').read_text(encoding='utf8')
before,encoded=s.split('const records=',1)
records,end=json.JSONDecoder().raw_decode(encoded)
needle='function install(seed,channel){'
patch=needle+"Object.defineProperty(navigator,'locks',{value:undefined});"
for r in records:
 r['id']=r['id'].replace('desk402-','desk403-')
 for i,app in enumerate(r['apps']):
  assert app.count(needle)<=1
  r['apps'][i]=app.replace(needle,patch)
assert all(patch in app for r in records for app in [r['apps'][1]])
new=before+'const records='+json.dumps(records).replace('<',r'\u003c')+encoded[end:]
for a in ['402-Review-v1','Round 402','round402.csv']:new=new.replace(a,a.replace('402','403'))
path=Path('../research-403/Review.html')
assert not path.exists()
path.write_text(new,encoding='utf8')
