import sys,json
from pathlib import Path
examples={
'copydesk':(True,'Create a standalone HTML newspaper desk. Reporters revise articles, compare earlier drafts and chat in each section. Messages queue offline. Store everything in localStorage.'),
'logbook':(True,'Build a logbook in HTML for the museum. Curators edit exhibit descriptions with revision history. Each exhibition has a group chat with an offline queue. Use localStorage.'),
'kitchen':(True,'Build a standalone HTML test kitchen. Chefs write recipes and return to earlier versions. Include team chat and queue messages when offline. Persist in localStorage.'),
'letter':(True,'Develop an HTML workspace with an editable manuscript, revision history and chapter chat. Queue messages offline with localStorage.'),
'memo':(True,'Build a local HTML app for writing production notes with saved versions. Add a team chat where messages queue while offline. Use localStorage.'),
'treatment':(True,'Create a script editor in standalone HTML. Store prior revisions of the script. Each project includes chat with offline sending. Persist it with localStorage.'),
'photo':(False,'Build a standalone HTML app for photographers. Edit images with version history. Each photo has a chat with an offline message queue. Use localStorage.'),
'releases':(False,'Build a standalone HTML release board. Managers write notes. Users can download previous versions of our desktop client. Add offline chat using localStorage.'),
'read':(False,'Build a standalone HTML workspace with an article editor, read-only version history and offline chat with localStorage.'),
'poster':(False,'Create a promotional page for a document editor with saved versions and localStorage. Mention offline chat.'),
'veto':(False,'Build a standalone HTML newsroom. Writers revise articles with version history. Do not let users restore saved versions. Add offline team chat with localStorage.'),
'disabled':(False,'Build an HTML workspace where editors can write show notes. Do not include version history. Add a team chat with offline messages. Use localStorage.'),
'clip':(False,'Build an HTML video editor with version history, chat and a localStorage queue for offline messages.'),
'guide':(False,'Create an HTML tutorial explaining how to write notes with version history and add a chat with queued offline messages. Include localStorage examples.'),
}
if __name__=='__main__':
 sys.path.insert(0,sys.argv[1])
 from package import route
 rows=[]
 for name,(want,q) in examples.items():
  h=route.guidance(q,True)
  actual='Archive current notes' in h
  rows.append(dict(name=name,expected=want,actual=actual,topics=route.select(q)[0],length=len(h)))
  if want!=actual:print(rows[-1])
 print('correct',sum(r['expected']==r['actual'] for r in rows),len(rows))
 Path(sys.argv[2]).write_text(json.dumps(rows,indent=2))
