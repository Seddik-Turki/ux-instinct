from pathlib import Path
import csv,hashlib,json,sys,importlib.util
rows=[]
for area,role,yes,no in [
 ('book studio','proofreader','revise each chapter','rename a chapter'),
 ('museum archive','historian','edit a transcript','edit a transcript URL'),
 ('classroom','teacher','write the lesson','record a lesson deadline'),
 ('publisher','copywriter','rewrite their press release','write a press release title'),
 ('film studio','screenwriter','polish the script','review script metadata'),
 ('nonprofit office','director','revise the full proposal','view the proposal'),
 ('newsroom','correspondent','draft a field report','draft a report summary title'),
 ('community archive','volunteer','edit a short story','choose a story cover'),
 ('catalog desk','copywriter','update the catalogue entry','update a catalogue entry status'),
 ('course builder','instructor','edit the tutorial','update the tutorial link'),
 ('audio desk','producer','revise an episode summary','set episode summary permissions'),
 ('creative workshop','novelist','edit their manuscript','edit feedback on the manuscript'),
 ('board meeting workspace','coordinator','draft the agenda','change the agenda order'),
 ('policy desk','analyst','update the document','edit the document owner'),
 ('magazine','editor','revise a travel article','review an article preview'),
 ('manual editor','contributor','rewrite our reference guide','edit the reference guide author')]:
 for active,action in [(True,yes),(False,no)]:
  for structure in [0,1]:
   q=(f'Create an app for a {area}. For each project the {role} can {action} and chat with a colleague. Include a switch for offline mode. Use localStorage.' if not structure else f'Build a {area} workspace. Each assignment has a private chat with the project team. Let the {role} {action}. Provide an offline switch and save data in IndexedDB.')+' Return a single-file HTML app.'
   rows.append(dict(area=area,structure=structure,expected=active,prompt=q))
source=json.dumps(rows)
print(hashlib.sha256(source.encode()).hexdigest())
for rev in sys.argv[1:]:
 spec=importlib.util.spec_from_file_location('m'+rev,Path('../research-'+rev+'/release/package/route.py'))
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 checked=[]
 for r in rows:
  h=m.guidance(r['prompt'],True)
  checked.append(dict(**r,active=bool(h),remote='Also on remote Send.' in h,size=len(h)))
 for active in [True,False]:
  g=[r for r in checked if r['expected']==active]
  print(rev,active,len(g),sum(r['remote'] for r in g),max(r['size'] for r in g))
 with open('holdout-'+rev+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(checked[0]));w.writeheader();w.writerows(checked)
