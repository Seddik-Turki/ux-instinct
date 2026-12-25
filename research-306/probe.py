from pathlib import Path
import sys,json,importlib.util
def load(n):
 src=Path(f'../research-{n}/release/package/route.py')
 spec=importlib.util.spec_from_file_location('route'+str(n),src)
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 return mod
old=load(301)
new=load(306) if Path('release/package/route.py').exists() else old
full=Path('../research-278/brief.txt').read_text().strip()
cases=[('primary',full)]
for phrase in ['revise the visitor briefing','edit the crew handover','draft the event bulletin','write an announcement','edit a lesson summary','revise the departure instructions','edit the visitor brief','write field notes','edit a report','update the safety briefing']:
 for viz in ['a tide chart','a capacity graph','a line chart of bookings','a static chart of arrivals','a meeting point']:
  cases.append(('positive',f'Build a trip desk. For each walk, {phrase} and message the guide. Include {viz} and an offline switch. Use localStorage as the simulated backend. Return a single standalone HTML file.'))
for phrase in ['view the visitor briefing','edit the briefing title','edit the announcement date','edit the briefing schedule','read the handover','edit the bulletin cover','edit the meeting point','change a heading','schedule an announcement','edit the briefing metadata','edit the handover time','edit the briefing template color','edit the announcement banner','edit the briefing icon','edit the handover checklist status','edit the announcement font','edit the briefing link','revise the briefing label','edit the day and view the briefing','edit the image accompanying the briefing','edit links to the announcement','edit tags for an announcement','edit the chat message about the briefing','do not edit the briefing']:
 for chart in ['a tide chart','a meeting point']:
  cases.append(('preserve',f'Build a trip desk. Let staff {phrase} and message the guide. Include {chart} and an offline switch. Use localStorage as the simulated backend.'))
for extra in ['a chart builder with draggable series','a zoomable chart with brush selection','a chart editor for the team','charts with drill down','an interactive chart with filters','an editable chart of visits']:
 cases.append(('chart',f'Build a trip desk. Let staff edit field notes and chat with guides. Include {extra} and an offline switch. Use localStorage as the simulated backend.'))
rows=[]
for kind,q in cases:
 a=old.guidance(q,True);b=new.guidance(q,True)
 def detect(x):return 'focused field' in x and 'project' in x and ('queue' in x.lower() or 'draft' in x.lower())
 ok=(detect(b) and len(b)<=1450 and ('chart' not in q or 'chart' in b.lower())) if kind in ['primary','positive'] else a==b
 rows.append(dict(kind=kind,case=q,before=detect(a),after=detect(b),ok=ok,size=len(b),old=old.plan(q)[0]))
for k in ['primary','positive','preserve','chart']:
 g=[r for r in rows if r['kind']==k];print(k,len(g),*[sum(x[i] for x in g) for i in ('before','after','ok')])
if new!=old:
 print([(r['case'][32:80],r['size']) for r in rows if not r['ok']][:14])
Path('probes.json').write_text(json.dumps(rows,indent=2))
Path('cue.txt').write_text(new.guidance(full,True))






