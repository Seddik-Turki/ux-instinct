from pathlib import Path
from zipfile import ZipFile
import csv,sys,json,subprocess,tempfile,hashlib
qs=[
'Build a WebGL office planner with movable desks. Include an editable handover document and a group chat.',
'Implement a 3D storefront designer where merchants can drag stands along the floor and chat with their decorator. Include a copy editor.',
'Create a 3D room configurator. Users can move sofas. They also write notes and message the designer.',
'Build a 3D workshop editor. Allow staff to place fixtures. Include a journal editor, chat with threaded replies, attachments and an offline switch.',
'Design an interactive 3D diorama. Players can slide objects along the ground, chat and write story notes.',
'Build a 3D logistics client with draggable boxes, a packing list and team messaging.',
'Make a 3D planning board where each model can be repositioned. Include an editable guide and live chat.',
'Create a 3D depot. Users drag crates across the platform and use the integrated chat to discuss delivery notes.',
'Build a 3D model inspection app. Include chat and a movable camera but no model manipulation.',
'Design a read-only 3D museum guide where you chat with a guide while exploring the gallery.',
'Build a 3D warehouse planner with draggable objects. Omit the chat feature.',
'Create a 3D store. Move objects and display a static screenshot of the chat.',
'Build a 3D furniture planner with item dragging. No messaging, no chat.',
'Develop a 3D map. Drag the chat window on top of it. The map itself is static.',
'Create a chat app that lets users drag and drop 3D model files into messages.',
'Build a 3D scene editor. Drag props across the floor, and show a chat icon linking to an external help page.']
print(hashlib.sha256(json.dumps(qs).encode()).hexdigest())
for n in sys.argv[1:]:
 with tempfile.TemporaryDirectory() as td,ZipFile(next(Path('../research-'+n).glob('UX*.zip'))) as z:
  for k in ['route.py','library.json']:Path(td,k).write_bytes(z.read('package/'+k))
  rows=[]
  for i,q in enumerate(qs):
   raw=subprocess.check_output([sys.executable,'route.py','hook-inline'],cwd=td,input=json.dumps(dict(prompt=q)),encoding='utf8')
   h=json.loads(raw or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
   mixed='screen axes' in h and 'remote Send' in h
   rows.append([i+1,q,int(i<8),int(mixed),len(h)])
   if (i<8)!=mixed:print(n,i+1,mixed,len(h))
  with open('holdout-'+n+'.csv','w',newline='') as stream:csv.writer(stream).writerows(rows)
