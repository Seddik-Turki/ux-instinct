from cases import *
from collections import Counter
forms=['caption','subtitle','book','poetry','poem','lyric','lyrics','screenwriting','screenplay','translation','manuscript','chapter','script','document','essay']
def prompts():
 for word in forms:
  for chat in ['team chat','a live chat room']:
   yield True,f'Create a workspace with a {word} editor and {chat}.'
   yield False,f'Create a read-only preview of a {word} editor with {chat}.'
   yield False,f'Build a {word} editor without {chat}.'
   yield False,f'Build a landing page for a {word} editor with {chat}.'
   yield False,f'Build a workspace with a {word} editor and {chat} disabled.'
 for action in ['edit subtitles','revise the captions','write a poem','draft lyrics','edit a screenplay','revise the manuscript','edit a chapter','write a script','edit the document','draft an essay']:
  yield True,f'Build a tool to {action} and chat with the team.'
  yield False,f'Build a tutorial on how to {action} and chat with the team.'
 for q in ['Show a chat with a book editor.','Build a messaging app for chatting with a translation editor.','Make a chat where users can message a poetry editor.','Build a job board for subtitle editors with chat.','Create chat for a book editor.','Show a document editor profile with a chat widget.','Build a chat where users can find a script editor.','Build a chat to hire a book editor.','Build a chat app for sending links to a chapter editor.','Build a chapter editor with a posts feed and live chat room.','Build a chat with live posts and an activity feed plus a caption editor.','Build a tool to edit subtitle fonts and chat with teammates.','Build chat and edit caption timestamps.','Build a chat to edit book covers.']:
  yield False,q
for n in sys.argv[1:]:
 r=load(n)
 rows=[]
 for want,q in prompts():
  h=r.guidance(q,True)
  rows.append(dict(want=want,actual='focused field' in h,q=q,topics=r.plan(q)[0],length=len(h)))
 Path(f'editor-{n}.json').write_text(json.dumps(rows,indent=2))
 print(n,Counter((x['want'],x['actual']) for x in rows),max(x['length'] for x in rows))
 for x in rows:
  if x['actual']!=x['want'] and not x['want']:print(x['q'],x['topics'])

