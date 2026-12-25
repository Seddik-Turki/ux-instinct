import sys,json
from pathlib import Path
sys.path.insert(0,'release')
from package import route
cases=[
 'Create a workspace for an archivist to revise artifact captions and message the curator.',
 'Build a field journal where scientists draft observations and message their supervisor.',
 'Build a record label app. Authors revise liner notes and chat with producers. Rearrange tracks.',
 'Create a committee workspace where a volunteer edits meeting minutes and chats with colleagues.',
 'Build a museum app where staff rewrite object captions and chat about each display.',
 'Build a home inspection workspace. Edit observations and chat with the contractor.',
 'Create a planning board. Editors can revise exhibit captions and chat. Rearrange panels.',
 'Build a collaboration app. Staff write meeting minutes and message the chair.',
 'Build a record shop. View liner notes and chat with staff.',
 'Build a status page about failed uploads of meeting minutes. Include support chat.',
 'Create a dashboard to edit observation count and chat with support.',
 'Build a chat viewer. Read a message about updating artifact captions.',
 'Build a photo gallery manager. Edit object captions, browse thumbnails and message the curator.',
 'Create an app to revise the meeting minutes title and chat with members.',
 'Build a service to sync observations and message the supervisor. No user interface.',
 'Create a static illustration of a team that writes meeting minutes and chats.'
]
rows=[]
for i,q in enumerate(cases):
 h=route.guidance(q,True)
 ids=route.plan(q)[0]
 active='focused field' in h and 'sent message' in h
 rows.append(dict(i=i,prompt=q,topics=ids,active=active,want=i<8,hint=h))
 if active!=(i<8):print(i,ids)
assert 'gallery' in rows[12]['topics']
print(sum(x['active']==x['want'] for x in rows),len(rows))
Path('fresh.json').write_text(json.dumps(rows,indent=2))
