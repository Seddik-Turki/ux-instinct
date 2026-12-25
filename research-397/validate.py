from cases2 import *
old=load(Path('../research-393/candidate/route.py'))
new=load(Path('candidate/route.py'))
with open('regression.csv','w',encoding='utf8',newline='') as f:
 w=csv.writer(f);w.writerow(['source','expected','prompt','previous','new'])
 for tag in ['development','unseen','final-set','sealed']:
  rows=list(csv.DictReader(Path('../research-393/'+tag+'.csv').open(encoding='utf8')))
  for r in rows:
   q='Build a 3D workbench. '+r['prompt']
   a,b=['signed angle' in m.guidance(q,True) for m in [old,new]]
   assert a==(r['candidate']=='True')
   w.writerow([tag,r['expected'],q,a,b])
   if b!=(r['expected']=='True'):print('miss',q)
  print(tag,len(rows))

