from pathlib import Path
import sys,json,importlib.util
def load(i):
 spec=importlib.util.spec_from_file_location('m'+str(i),Path('../research-'+str(i)+'/release/package/route.py'))
 m=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(m)
 return m
old,new=map(load,[332,333])
q=Path('../research-325/brief.txt').read_text().strip()
yes=['edit the article','write an article','draft an article','update the article','revise an article','write a feature article','edit the entire article','draft new articles','rewrite the selected article','revise each news article','update their magazine articles','edit our travel articles','revise the article']
no=['edit the article '+t for t in ['price','link','headline','title','schedule','print date','template','metadata','author','assignment','font','tags','thumbnail','cover','layout','illustration','status','URL','image','settings','visibility']]+['edit links to the article','edit their comments on the article','edit a review of the article','update the list of articles','read the article','discuss the article','view the article','never edit the article','not edit the article','edit the assignment for the article','only edit the article title']
rows=[]
for expected,items in [(True,yes),(False,no)]:
 for action in items:
  for wording in ['as the simulated backend','for the backend']:
   prompt=q.replace('revise the article',action).replace('as the simulated backend',wording)
   a,b=[m.guidance(prompt,True) for m in (old,new)]
   rows.append(dict(action=action,wording=wording,expected=expected,old='Also on remote Send.' in a,new='Also on remote Send.' in b,size=len(b)))
for prompt in ['Write a backend service to queue chat messages. Use localStorage for the backend.', 'Implement a server that stores messages. Use IndexedDB for the backend.', 'Write a database migration for chat. Use browser storage for the backend.', 'Write a tutorial on using localStorage for the backend of a chat app.', 'Build a CLI command to export messages from IndexedDB for the backend.']:
 a,b=[m.guidance(prompt,True) for m in (old,new)]
 print(prompt[:36],len(a),len(b))
 rows.append(dict(action=prompt,wording='exclude',expected=False,old=bool(a),new=bool(b),size=len(b)))
Path('editorial.json').write_text(json.dumps(rows,indent=2))
print(len(rows),sum(r['old']!=r['expected'] for r in rows),max(r['size'] for r in rows))
failed=[r for r in rows if r['new']!=r['expected'] or r['size']>1450]
print(len(failed),failed[:4])
assert not failed
