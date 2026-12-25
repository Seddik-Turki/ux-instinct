from evaluate import *
import hashlib,csv
def read(x):return json.loads((root/x).read_text(encoding='utf8'))
tests=read('../research-69/holdout.json')+read('transfer.json')+read('unseen.json')
a,b=[assess(k,tests) for k in ['baseline','release']]
assert all(r['ok'] for r in assess('release',read('../research-68/cases.json')+read('../research-68/fresh.json')))
rows=[dict(prompt=x['prompt'],versions=[x,y]) for x,y in zip(a,b)]
for i,j in [(0,20),(20,36),(36,len(tests))]:
 print(i,j,[sum(r['ok'] for r in s[i:j]) for s in [a,b]])
print('misses',[(i+1,r['ids']) for i,r in enumerate(b) if not r['ok']])
with open('results.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['id','group','brief','required','excluded','before','after','before_ok','after_ok'])
 for i,(x,y) in enumerate(zip(a,b)):
  w.writerow([i+1,'prior' if i<20 else 'development' if i<36 else 'unseen',*tests[i],' '.join(x['ids']),' '.join(y['ids']),x['ok'],y['ok']])
s=(root.parent/'research-68/index.tpl').read_text(encoding='utf8').replace('2.16.0','2.16.1').replace('2.15.1','2.16.0').replace('ux68-v1','ux70-v1').replace('STUDY 68','STUDY 70').replace('routing-68','routing-70').replace(' The app trials below are from earlier studies.',' Briefs 37–52 were scored after freezing the candidate.').replace('i=0,mode','i=36,mode')
s=s[:s.index('<footer>')]+'''<footer><a href="results.csv">Detailed scores</a> · <a href="UX-Instinct-v2.16.1-preview.zip">Skill preview</a></footer>'''+s[s.index('<script>'):]
(root/'Start.html').write_text(s.replace('__DATA__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
print(hashlib.sha256(Path('UX-Instinct-v2.16.1-preview.zip').read_bytes()).hexdigest())
