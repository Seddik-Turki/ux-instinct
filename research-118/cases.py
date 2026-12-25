from pathlib import Path
import json
q=Path('brief.txt').read_text().strip()
cases=[(1,q),(1,q+' No version history.'),(1,q.replace('autosave','no autosave')),(1,q.replace('show notes','episode summaries')),(1,q.replace('show notes','episode scripts')),(1,q.replace('show notes','production notes').replace('localStorage','IndexedDB')),(1,'Build a workspace where authors draft articles and chat about them with editors.'),(1,'Create a rehearsal room with an editable script and team chat.'),(1,'Make an app to revise recipes and send messages to the kitchen.'),(1,'Create a notebook where people take notes and chat with classmates.'),(1,'Build a report editor alongside the project chat. Keep everything in localStorage.'),(1,'Build a meeting app. Write summaries for each meeting and chat with other attendees.'),(0,'Build a chat where users edit messages and send replies.'),(0,'Build a chat and display read-only meeting notes.'),(0,'Create a chat alongside articles that readers cannot edit.'),(0,'Build a landing page for a collaborative document editor with team chat.'),(0,'Build a document editor with no chat.'),(0,'Build a report editor. Do not include chat.'),(0,'Build an editor for chat messages with offline sending.'),(0,'Build a team messaging app where users can edit their profile descriptions.'),(0,'Make a chat app that can send document links.'),(0,'Build a dashboard showing how many documents people edit and how many messages they send.'),(0,'Write an article about a team chat app.'),(0,'Build a contacts list with a chat column and an address editor.')]
if __name__=='__main__':
 import sys
 sys.path.insert(0,'../research-116/release/package')
 import route
 for want,s in cases:
  ids=route.plan(s)[0]
  print(want,s[:39],ids)

