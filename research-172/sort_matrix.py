from pathlib import Path
import importlib.util,json
cases=[
('Build a podcast studio. Hosts edit the podcast script, chat and rearrange segments.',1),
('Make a production workspace to revise a broadcast script and chat with producers. Reorder cues with drag and drop.',1),
('Design a writing app. Edit the screenplay and chat. Reorder scenes.',1),
('Create a newsroom where editors edit the article body and chat. Reorder headlines.',1),
('Build a lesson planner. Teachers edit instructions and chat. Reorder activities.',1),
('Build a book planner. Revise the synopsis and chat. Reorder chapters.',1),
('Build an app for a film crew. Revise production notes and chat. Reorder scenes.',1),
('Build a radio studio. Producers revise the presenter script and chat with talent. Rearrange tracks.',1),
('Build a workspace to edit the deployment script and chat. Reorder scenes.',0),
('Build a workspace to edit a host script for Linux and chat. Reorder jobs.',0),
('Build a workspace to edit the presenter script title and chat. Reorder scenes.',0),
('Build a workspace to read a screenplay and chat. Reorder scenes.',0),
('Build a workspace to edit the radio script without chat. Reorder scenes.',0),
('Build a workspace to edit production notes and view chat transcripts. Reorder scenes.',0),
('Build a workspace to edit a message about a voiceover script and chat. Reorder scenes.',0),
('Build a workspace for chat and rearrange segments. Edit the presenter script font.',0),
]
for n in [168,172]:
 path=Path('../research-'+str(n)+'/release/package/route.py')
 spec=importlib.util.spec_from_file_location('route',path)
 r=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(r)
 rows=[]
 for i,(q,want) in enumerate(cases):
  for tail in ['',' Return standalone HTML with localStorage.']:
   h=r.guidance(q+tail,True)
   topics=r.plan(q+tail)[0]
   active='focused field' in h and 'sent message' in h and ('sortable' not in topics or 'keyboard' in h)
   rows.append(dict(prompt=q+tail,topics=topics,expected=want,active=active,length=len(h)))
   if active!=want and not tail:print(n,i,topics)
 print(n,sum(t['expected']==t['active'] for t in rows),len(rows),max(t['length'] for t in rows))
 Path(f'sort-{n}.json').write_text(json.dumps(rows,indent=2))
