import json,sqlite3,runpy
import ballots as a
choices=runpy.run_path(str(a.root/'review-hub/server.py'))['choices']
groups=a.layout()
records=[dict(id=k,model=v[1],taskCheck=1) for k,v in groups.items()]
def fixture(side='A',phase=2,digest='fixture'):
 other='B' if side=='A' else 'A'
 rows=[]
 for i in range(8):
  voted=phase or i==0
  first=['done','stuck'] if phase else [None,None]
  prompted=['skip','done'] if i==0 else ['stuck','done']
  if side=='B':first.reverse();prompted.reverse()
  rows.append(dict(side=side,design=('Tie' if i==1 else other) if voted else None,behavior=side if voted else None,seen=False,designSeen=False,behaviorSeen=False,task=dict(first=first,prompted=prompted if phase==2 else [None,None],hint=phase==2)))
 return json.dumps(dict(digest=digest,votes=choices(rows,records)))
db=sqlite3.connect(':memory:')
db.execute('create table ballots(gallery text,payload text)')
def run(*payloads):
 db.execute('delete from ballots')
 db.executemany('insert into ballots values (?,?)',[(a.key,p) for p in payloads])
 db.commit()
 trace=[]
 db.set_trace_callback(trace.append)
 result=a.analyze(db,'fixture',groups)
 assert bool(result['reports'])==any(s.startswith('SELECT payload FROM') for s in trace)
 return result
for p in [(),(fixture(phase=0),),(fixture(phase=1),),(fixture(),fixture(phase=0))]:
 r=run(*p)
 assert not r['reports'] and 'masked' in a.display(r) and all(t[1] not in a.display(r) for t in groups.values())
r=run(fixture(digest='old',phase=0),fixture(),fixture('B'))
x,y=r['reports']
assert x==y and len(x)==9
c=x['all']
assert (c['design_baseline'],c['design_Tie'],c['behavior_candidate'],c['design_loss_interaction_win'])==(7,1,8,7)
assert (c['first_matched'],c['first_skill_done'],c['first_plain_done'])==(8,8,0)
assert (c['prompted_matched'],c['prompted_skill_done'],c['prompted_plain_done'])==(7,0,7)
for app,model,_ in groups.values():
 assert x[model]['first_matched']==x[app]['first_matched']==4 and x[app+' / '+model]['first_matched']==2
for field,value in [('designAfterReveal',True),('designWinner','Tie'),('trial','invalid')]:
 votes=json.loads(fixture())['votes']
 votes[0][field]=value
 try:a.score(votes,groups)
 except ValueError:continue
 raise AssertionError(field)
print('Passed masking, separate ballots, swapping, skips, ties, strata, conflict and invalid ballot checks')
