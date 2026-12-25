from evaluate import *
import csv,hashlib,zipfile
def read(x):return json.loads((root/x).read_text(encoding='utf8'))
assert hashlib.sha256(Path('UX-Instinct-v2.16.3-preview.zip').read_bytes()).hexdigest()=='159f340a5d7d53f64ce4637aa6d2fc6363de0a79580243078a4df762cb5326cb'
tests=read('cases.json')+read('unseen.json')+read('fresh.json')
with zipfile.ZipFile('initial.zip') as z:z.extractall('initial')
a,c,b=[assess(k,tests) for k in ['baseline','initial','release']]
for i in range(0,48,16):print(i,[sum(x['ok'] for x in arm[i:i+16]) for arm in [a,c,b]])
rows=[dict(prompt=x['prompt'],versions=[x,y]) for x,y in zip(a,b)]
with open('results.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['id','group','brief','required','excluded','before','initial','after','before_ok','initial_ok','after_ok','hint_chars','checks_chars'])
 for i,(x,z,y) in enumerate(zip(a,c,b)):
  w.writerow([i+1,['development','refinement','holdout'][i//16],*tests[i],*[' '.join(v['ids']) for v in [x,z,y]],x['ok'],z['ok'],y['ok'],len(y['hint']),len(y['checks'])])
print('max',max(len(y['hint']) for y in b),max(len(y['checks']) for y in b))
s=(root.parent/'research-68/index.tpl').read_text(encoding='utf8').replace('2.16.0','2.16.3').replace('2.15.1','2.16.2').replace('ux68-v1','ux75-v1').replace('STUDY 68','STUDY 75').replace('routing-68','routing-75').replace(' The app trials below are from earlier studies.',' Briefs 33–48 are held out.').replace('i=0,mode','i=32,mode')
s=s[:s.index('<footer>')]+'''<footer><a href="Block.html">Try the interrupted drag</a> · <a href="results.csv">Detailed scores</a> · <a href="UX-Instinct-v2.16.3-preview.zip">Skill preview</a></footer>'''+s[s.index('<script>'):]
(root/'Start.html').write_text(s.replace('__DATA__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
q=Path('../research-70/qa.py').read_text().replace('Study70','Study75').replace('2.16.1','2.16.3').replace('52','48').replace('36','32').replace('37','33')
Path('qa.py').write_text(q)
Path('Block.html').write_bytes(Path('../research-74/Review.html').read_bytes())
old=[]
for src in ['68/cases','68/fresh','69/holdout','70/transfer','70/unseen']:
 n,k=src.split('/')
 old+=read('../research-'+n+'/'+k+'.json')
for folder in ['baseline','release']:assess(folder,old)
