"""Fresh prompts scored once with the frozen selector builds. All data synthetic."""
from pathlib import Path
import sys,json,hashlib
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent))
import probes
cases=[
 ('chat outbox','Build a messenger for the repair crew that works in areas with intermittent connectivity.'),
 ('chat outbox','A chat sent on a train is duplicated when service comes back.'),
 ('chat correction','Let me withdraw the last post in the team conversation.'),
 ('chat forwarding','Add a way to share a reply with another group in chat.'),
 ('chat','Make a project inbox for private and group messages.'),
 ('chat outbox','Create an event chat for attendees without internet.'),
 ('reviewedits','Add inline annotations to a contract reader.'),
 ('reviewedits','Create a space where writers can comment on a selected sentence.'),
 ('reviewedits','Let a copy editor approve individual changes in a chapter.'),
 ('editor versions','Build a manuscript editor with revision history.'),
 ('reviewedits','In the document, my feedback moves to a different sentence when a line is added.'),
 ('reviewedits','Build an editor with a suggestion mode and authorship.'),
 ('reentry','Make a grant application that can be saved today and finished tomorrow.'),
 ('reentry','Create a setup wizard in which people can stop and come back next week.'),
 ('reentry','After a restart users lose the answers in a questionnaire.'),
 ('reentry','The registration form is blank when I refresh it.'),
 ('reentry','Let visitors complete an application form later.'),
 ('reentry','Build a survey that remembers where the respondent stopped.'),
 ('picking','Develop a 3D scene with an object hierarchy and clickable objects.'),
 ('picking','Let customers tap a wheel in the WebGL model to highlight it.'),
 ('framing','Create a CAD workspace with a navigation cube.'),
 ('framing','The 3D camera should bring the active object into view.'),
 ('framing picking','Build a 3D assembly inspector with selectable parts and a fit selection button.'),
 ('picking','Create a WebGL model where selecting a name in the sidebar lights up the matching part.'),
 ('!outbox chat','Create a monitor for failed messages in an event bus.'),
 ('!correction','Change the message above the button on the signup form.'),
 ('!outbox','Design a conversation archive without offline chat.'),
 ('!reviewedits','Add a dropdown of suggested search terms to the document list.'),
 ('!versions','Make a gallery of manuscripts without revision history.'),
 ('!reentry','Build an upload form for a resume and cover letter.'),
 ('!reentry','Create a course library with a watch later list.'),
 ('!reentry','Show a preview of a finished form in the help section.'),
 ('!framing picking','Create a 2D poster about camera controls.'),
 ('!picking','Show the parts list below the video.'),
 ('!framing','Create a 3D viewer without a view cube.'),
 ('!framing picking','Write documentation on using a CAD viewport and component tree.')]
def evaluate(path):
 m=probes.load(path)
 out=[]
 for intended,q in cases:
  keys,body=m.select(q)
  negative=intended.startswith('!')
  passed=not set(intended[1:].split())&set(keys) if negative else set(intended.split())<=set(keys)
  assert len(body)<=1450 and len(keys)<=4
  out.append(dict(prompt=q,expected=intended,keys=keys,passed=passed,negative=negative,chars=len(body)))
 return out
if __name__=='__main__':
 runs={}
 for version,path in [('2.8.2',root.parent/'focus'),('2.9',root)]:
  manifest=json.loads((path/'manifest.json').read_text())
  for name,v in manifest['files'].items():assert hashlib.sha256((path/'release'/name).read_bytes()).hexdigest()==v
  d=runs[version]=evaluate(path)
  print(version,[sum(r['passed'] for r in d if r['negative']==b) for b in [False,True]])
  print([i for i,r in enumerate(d) if not r['passed']])
 (root/'unseen-results.json').write_text(json.dumps(runs,indent=2))
