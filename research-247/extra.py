from cases import *
positives=['Build a lyric editor with private chat rooms for musicians.','Create an app where authors can draft an essay and chat with coaches.','Design a subtitle editor featuring a live group chat.','Build an online tool to write a script and chat with a director.','Create a caption editor and team chat for photo shoots.','Add a poetry editor alongside a team conversation.','Create an app with chat and a screenplay editor.','Build a translation editor with a chat room for reviewers.','Build a workspace with a chapter editor and private chat room.','Build a shared editor for subtitles and live chat.','Make a chat with a document editor pane.','Create a poetry editor and an Arabic chat room.','Build a text editor and chat room with drafts.']
negatives=['Write a script and chat with the team.','Draft an essay and chat with my tutor.','Create a shell script to chat with the editor.','Build a tool to automatically draft an essay and chat with a bot.','Build a chat room to contact a poetry editor.','Build a community with a feed of posts, live chat room and article editor.','Show a static mockup of the subtitle editor with chat room.','Build a team chat app with a link to the subtitle editor.','Add chat to a directory of book editors.','Build a subtitle editor and make chat unavailable.','Build chat for hiring a translation editor.','Build a document editor and a chat room for later, no messaging now.','Build a chat room for each manuscript, no manuscript editor.','Build an activity feed, a text editor and a chat room.','Build a chat UI with a disabled caption editor.']
for n in sys.argv[1:]:
 r=load(n);rows=[]
 for q in positives+negatives:
  h=r.guidance(q,True)
  rows.append(dict(want=q in positives,actual='focused field' in h,q=q,ids=r.plan(q)[0]))
 Path('extra-'+n+'.json').write_text(json.dumps(rows,indent=2))
 print(n,sum(d['want']==d['actual'] for d in rows),len(rows))
 if n=='243':
  for d in rows:
   if d['want']!=d['actual']:print(d)

