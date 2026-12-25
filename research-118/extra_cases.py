from pathlib import Path
import sys,json
sys.path.insert(0,'release/package')
import route
cases=[
(1,'Create a place to write lecture notes and message classmates in a group chat.'),
(1,'Build a news desk with a chat panel and a document editor. Do not include version history.'),
(1,'Create an app for tutors. Let them write lesson summaries while chatting with parents in the same workspace.'),
(1,'Build a text editor and team chat for the translation desk.'),
(1,'Make a study tool with notes you can edit alongside live chat.'),
(1,'Build a collaborative workspace with group chat. Allow editing the agenda and meeting notes.'),
(1,'Build a chat pane next to an editable article. Store both in IndexedDB.'),
(1,'Build a writer’s workspace. Let me draft a manuscript and chat with my editor. No autosave.'),
(1,'Create a document editor and a separate chat. No message queue.'),
(1,'Build a chat room and a shared scratchpad for writing notes.'),
(0,'Create a chat app where users write notes to each other.'),
(0,'Build a messaging app. Draft messages and send notes in a chat thread.'),
(0,'Make a document editor without a chat panel.'),
(0,'Build a dashboard about people who write manuscripts while using chat.'),
(0,'Build an article editor. Omit the messaging panel.'),
(0,'Design a marketing site for a report editor with team chat.'),
(0,'Make a read-only article editor mockup with example chat.'),
(0,'Build a chat transcript editor for revising transcripts after a meeting.'),
(0,'Design a document editor with chat disabled.'),
(0,'Create a chat feature for posting links to a document editor in another app.')]
rows=[]
for want,msg in cases:
 hint=route.guidance(msg,True)
 ok='Scope undo and redo to the focused field' in hint
 if want!=ok:print(want,msg,route.plan(msg)[0])
 rows.append(dict(msg=msg,want=want,ok=ok))
print(sum(x['want']==x['ok'] for x in rows))
p=Path('extra.json')
if p.exists():p=Path('recheck.json')
p.write_text(json.dumps(rows,indent=2))

