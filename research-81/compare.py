from evaluate import *
import csv,hashlib,zipfile
def read(x):return json.loads((root/x).read_text(encoding='utf8'))
assert hashlib.sha256(Path('UX-Instinct-v2.16.5-preview.zip').read_bytes()).hexdigest()=='ab1f0c3e176894b14d1798fe42420acdccdbd6e49065ea133cc7ebbe846e4779'
tests=read('fresh.json')+read('holdout.json')
a,b=[assess(k,tests) for k in ['baseline','release']]
rows=[dict(prompt=x['prompt'],versions=[x,y]) for x,y in zip(a,b)]
with open('results.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['id','brief','required','excluded','before','after','before_ok','after_ok','cue','rule','hint_chars','checks_chars'])
 for i,(x,y) in enumerate(zip(a,b)):
  cue='IME preedit' in y['hint']
  rule='IME preedit' in y['checks']
  print(i+1,y['ids'],cue,rule,y['ok'])
  w.writerow([i+1,*tests[i],*[' '.join(v['ids']) for v in [x,y]],x['ok'],y['ok'],cue,rule,len(y['hint']),len(y['checks'])])
print('max',max(len(y['hint']) for y in b),max(len(y['checks']) for y in b))
s=(root.parent/'research-68/index.tpl').read_text(encoding='utf8').replace('2.16.0','2.16.5').replace('2.15.1','2.16.4').replace('ux68-v1','ux81-v1').replace('STUDY 68','STUDY 81').replace('routing-68','routing-81').replace(' The app trials below are from earlier studies.',' Try both Margin replays below after voting.')
s=s[:s.index('<footer>')]+'''<footer><a href="Review.html">Margin · original apps</a> · <a href="Revision.html">Margin · manual fix</a> · <a href="results.csv">Scores</a> · <a href="UX-Instinct-v2.16.5-preview.zip">Skill preview</a></footer>'''+s[s.index('<script>'):]
(root/'Start.html').write_text(s.replace('__DATA__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
q=Path('../research-75/qa.py').read_text().replace('Study75','Study81').replace('2.16.3','2.16.5').replace('48','28').replace('32','0').replace('33','1')
Path('qa.py').write_text(q)
for page in ['Review.html','Revision.html']:Path(page).write_bytes(Path('../research-80',page).read_bytes())
old=[]
for src in ['68/cases','68/fresh','69/holdout','70/transfer','70/unseen','75/cases','75/unseen','75/fresh','79/fresh','79/holdout']:
 n,k=src.split('/')
 old+=read('../research-'+n+'/'+k+'.json')
before,after=[assess(folder,old) for folder in ['baseline','release']]
for i,(x,y) in enumerate(zip(before,after)):
 if x['ids']!=y['ids']:print(i+1,x['ids'],y['ids'])
 assert not x['ok'] or y['ok']
