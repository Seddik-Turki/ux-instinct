from pathlib import Path
import json,hashlib,importlib.util,csv
versions=[326,333]
assert hashlib.sha256(next(Path('../research-333').glob('UX*.zip')).read_bytes()).hexdigest()=='bf9e5652150fbcef8f4cebcb5504d55aaaa42c842651494f03a807e554e3c7b5'
templates=[
'Build a book production app for three serials. Authors can {0} and chat with their proofreaders. Add an offline switch and use IndexedDB. Return standalone HTML.',
'Create a newsroom workspace in one self-contained HTML file with localStorage. Each dispatch includes team chat and an offline toggle. Let reporters {0}.',
'Implement a standalone HTML desk to {0} and chat with the client about each event. It needs an offline mode switch and localStorage.',
'Make a museum workspace. For each room we need to {0}. Include a group chat with the curators and offline mode. Save to IndexedDB. Deliver a single-file HTML app.',
'Build a standalone HTML project board for a documentary crew. We chat with the director, {0}, and queue outgoing messages while offline. Use localStorage.',
'Build a music journalism workspace. Writers can {0} alongside chat with the review editor. Include a switch for offline mode and store the data in localStorage. Return standalone HTML.',
'Make a standalone HTML lesson planning tool with localStorage, an offline switch and a discussion chat with instructors. Trainers can {0}.',
'Create a studio app with one chat per collection, localStorage, and a button to work offline. A designer can {0}. Output a standalone HTML file.',
'Build a legal drafting workspace in standalone HTML backed by IndexedDB. Include an offline toggle. Users {0} and chat privately about each case.',
'Create a single-file HTML app where project leads {0} and exchange messages with stakeholders. Add offline message queuing and localStorage.'
]
phrases=[('revise the first chapter','edit the chapter number'),('rewrite a dispatch','edit the dispatch timestamp'),('draft an event description','edit the event URL'),('edit the exhibit captions','edit the exhibit dimensions'),('revise the narration script','edit the shooting schedule'),('write the review text','change review scores'),('rewrite the lesson','edit the lesson duration'),('revise the product description','revise the product price'),('edit the contract wording','edit the contract expiry date'),('update the project brief','update the project budget')]
cases=[dict(i=i+1,want=j==0,prompt=t.format(obj)) for i,(t,pair) in enumerate(zip(templates,phrases)) for j,obj in enumerate(pair)]
print(hashlib.sha256(json.dumps(cases).encode()).hexdigest())
for rev in versions:
 spec=importlib.util.spec_from_file_location('m'+str(rev),Path('../research-'+str(rev)+'/release/package/route.py'))
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 rows=[]
 for row in cases:
  h=m.guidance(row['prompt'],True)
  rows.append(dict(**row,anyCue=bool(h),history='Scope undo and redo' in h,remote='Also on remote Send.' in h,size=len(h)))
 with open('blind-'+str(rev)+'.csv','w',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
 for want in [True,False]:
  g=[r for r in rows if r['want']==want]
  print(rev,want,len(g),*[sum(x[k] for x in g) for k in ['anyCue','history','remote']], [x['i'] for x in g if x['remote']!=want])

