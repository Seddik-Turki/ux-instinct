from cases import *
tests=[
 ('Make an app where curators edit exhibition essays and chat with conservators.',1),
 ('Build an editor to revise an essay and chat about research.',1),
 ('Make a workspace where volunteers write the essay and chat with peers.',1),
 ('Build a theatre catalogue. Directors can edit programme essays and chat with the crew.',1),
 ('Design a newsroom. Staff can revise photo essays and chat with editors.',1),
 ('Create a workspace to write essay outlines and chat.',0),
 ('Create an app to edit comments on an essay and chat.',0),
 ('Build a workspace to edit a critique of an essay and chat.',0),
 ('Build an app to edit a prompt for an essay and chat.',0),
 ('Make an app to read essays and chat.',0),
 ('Create an essay grading workspace to edit essay ratings and chat.',0),
 ('Make an app where users can edit an essay heading and chat.',0)]
for n in [184,187]:
 m=load(n)
 rows=[]
 for q,want in tests:
  q+=end.split('team.')[1]
  h=m.guidance(q,True)
  rows.append(dict(prompt=q,expected=want,activated='both drafts selectable' in h,size=len(h)))
 print(n,[i for i,r in enumerate(rows) if r['expected']!=r['activated']])
 Path('verify-'+str(n)+'.json').write_text(json.dumps(rows,indent=2))
