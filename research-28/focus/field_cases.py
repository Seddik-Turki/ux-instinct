"""Independent challenge prompts for the frozen selector. Published once used."""
from pathlib import Path
import importlib.util,json,statistics
root=Path(__file__).resolve().parent
cases={
 'chat':[
 ('Create a team inbox where crews exchange notes in separate channels.','chat'),
 ('Build a staff chat for a campsite where connectivity cuts out.','chat outbox'),
 ('Make the community messenger usable on the subway with no signal.','chat outbox'),
 ('Occasionally my message goes out twice after I switch networks.','outbox'),
 ('Let organizers send a post from one conversation into another.','forwarding'),
 ('Give group members a way to retract what they just sent.','correction'),
 ('Fix a typo in the welcome message in our README.','-'),
 ('Add a new theme to the message queue admin tool, styling only.','-'),
 ('Create a form to edit the message shown above a payment button.','!correction'),
 ('Build a message broker monitoring dashboard with queue depth and latency.','!outbox')],
 'doc':[
 ('Create a collaborative writing desk where a publisher can mark up a chapter.','editor reviewedits'),
 ('Add a mode where authors approve edits one at a time in the manuscript.','reviewedits'),
 ('Let people leave notes on highlighted passages in the document.','reviewedits'),
 ('Build a page to compare two revisions of a contract.','versions'),
 ('The editor keeps applying a comment to the wrong paragraph.','reviewedits'),
 ('Support a shared document with revision history.','versions'),
 ('Write a changelog summarizing the revised contract.','-'),
 ('Build a retail dashboard with product suggestions.','!reviewedits'),
 ('Make a UI for comparing versions of the app in the release catalog.','!reviewedits'),
 ('Improve the autocomplete for searching the document archive.','!reviewedits')],
 'resume':[
 ('Make a permit application people can start on Monday and finish on Friday.','reentry'),
 ('Fix the intake form. A browser restart makes everyone start over.','reentry'),
 ('My draft vanished when I refreshed the page.','reentry'),
 ('Build a grant submission wizard where people can leave and come back later.','reentry'),
 ('Keep the unsent answers when a survey participant comes back.','reentry'),
 ('Build a multi-page registration form with a save for later button.','reentry'),
 ('Implement a resume builder for students.','!reentry'),
 ('Make a video player with a resume playback action.','!reentry'),
 ('Explain how to restore a session.','-'),
 ('Make a countdown until applications reopen.','!reentry')],
 'parts':[
 ('Build a WebGL cutaway with a parts list that selects matching objects in the model.','picking'),
 ('Make a 3D exploded diagram of a gearbox with a component tree.','picking framing'),
 ('When I tap a bolt in the 3D scene a different part lights up.','picking'),
 ('Build a model viewer that brings the chosen part into view.','framing'),
 ('Let me inspect a selected mesh up close in a 3D scene.','framing'),
 ('Build a CAD viewport with a view cube and a scene tree.','framing picking'),
 ('Add a parts list to the order confirmation screen.','!picking framing'),
 ('Create a static landing page for a 3D parts viewer.','-'),
 ('Build a 2D map with selectable shapes.','!picking framing'),
 ('Fix the typo in the 3D navigation cube tooltip.','-')]}
def run(path):
 spec=importlib.util.spec_from_file_location('router',path/'release/package/route.py')
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 records=[]
 for topic,examples in cases.items():
  for prompt,expect in examples:
   keys,body=mod.select(prompt)
   boundary=expect[0] in '-!'
   if expect=='-':ok=not keys
   elif boundary:ok=not set(expect[1:].split()).intersection(keys)
   else:ok=set(expect.split())<=set(keys)
   assert len(keys)<=4 and len(body)<=1450
   records.append(dict(topic=topic,prompt=prompt,expected=expect,keys=keys,passed=ok,boundary=boundary,characters=len(body)))
 return records
if __name__=='__main__':
 data=run(root)
 (root/'field-cases.json').write_text(json.dumps(data,indent=2))
 for topic in cases:
  sub=[r for r in data if r['topic']==topic]
  print(topic,[sum(r['passed'] for r in sub if r['boundary']==b) for b in [False,True]])
  print([(i,r['keys']) for i,r in enumerate(sub) if not r['passed']])
