from pathlib import Path
import sys,json,hashlib,csv,importlib.util
cases=[
('Minutes','staff can edit meeting minutes','staff can set a date for the meeting minutes'),
('Newsletter','maintain the newsletter body','edit newsletter audience filters'),
('Proceedings','revise each abstract','revise each abstract submission deadline'),
('Exhibition labels','change the wall label text','adjust wall label colours'),
('Show planning','write the running commentary','write the event title'),
('Workshop','rewrite the lesson','rename the lesson'),
('Radio','edit a broadcast script','edit a broadcast script filename'),
('Guide','revise the reference guide','revise links to the reference guide'),
('Magazine','edit a feature article','edit image credits on a feature article'),
('Contracts','make the contract wording editable','update the contract status'),
('Operations','edit the handover','edit the handover schedule'),
('Subtitles','draft subtitles','set the subtitle language')]
rows=[]
for title,pos,neg in cases:
 for target,op in [(True,pos),(False,neg)]:
  for k in range(2):
   verb=op if op.startswith('staff') else 'staff can '+op
   question=(f'Create a {title} dashboard with a workspace for each assignment. In it {verb} and chat with the coordinator. Add an offline switch. Use localStorage for data. Return standalone HTML.' if k==0 else f'Build an app for a {title} team. Include project chat, an offline toggle, and a place where {verb}. Store everything in IndexedDB. Return one single-file HTML page.')
   rows.append(dict(area=title,target=target,variant=k,prompt=question))
print(hashlib.sha256(json.dumps(rows).encode()).hexdigest())
for rev in sys.argv[1:]:
 spec=importlib.util.spec_from_file_location('v'+rev,Path('../research-'+rev+'/release/package/route.py'))
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 data=[]
 for r in rows:
  h=m.guidance(r['prompt'],True)
  data.append(dict(**r,active=bool(h),history='Scope undo and redo' in h,remote='Also on remote Send.' in h,length=len(h)))
 with open('unseen-'+rev+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
 for target in [True,False]:
  g=[x for x in data if x['target']==target]
  print(rev,target,len(g),*[sum(r[k] for r in g) for k in ['active','history','remote']])
  if rev=='332': print('errors',[(r['area'],r['variant']) for r in g if r['remote']!=target])
