"""Synthetic development cases. Never treat tuning examples as blind samples."""
import importlib.util,json,statistics
from pathlib import Path
root=Path(__file__).resolve().parent
groups={
'correction':[
'Let people fix a typo in a message they already sent',
'Add delete for everyone to direct messages',
'Build a chat where people can take back a message',
'Make it possible to change the last message in the conversation'],
'forwarding':[
'Add an action to forward a message to another channel',
'Let me send a copy of a message to another room',
'Build a messenger with message forwarding',
'Allow forwarding selected messages from chat'],
'outbox':[
'When I reconnect the same chat message appears twice',
'Make failed messages retryable in team channels',
'Build a messenger that works offline',
'Fix duplicate sends in our group chat'],
'reviewedits':[
'Build a manuscript editor with inline comments',
'Make a space where reviewers can propose changes to paragraphs',
'Create a redlining tool for contracts',
'Let authors approve or reject individual suggestions'],
'versions':[
'Build a collaborative editor that can compare two revisions',
'Show version history in our word processor',
'Fix save conflicts while editing a shared document',
'When I save a document it overwrites changes from another tab'],
'reentry':[
'Keep my place in the application if I close the tab',
'Build a form that users can finish later',
'Let me pick up where I left off in the wizard',
'The checkout loses progress after a reload'],
'picking':[
'Build a 3D assembly with clickable parts',
'Add mesh selection to a WebGL viewer',
'In our CAD viewer clicking a part selects the wrong one',
'Let me choose a component in the 3D model'],
'framing':[
'Make the 3D camera orbit around the selected component',
'Build a parts viewer in Three.js',
'Create a 3D catalog with exploded views',
'Add a navigation cube to the CAD viewer'],
'!':[
'Build an SVG drawing app with marquee selection',
'Add a focus on the model section to the course',
'Create a 3D viewer without object picking',
'Build a viewer without a navigation cube for a 3D scene',
'Add logging for message delivery in the backend',
'Write documentation for tracking changes',
'Create an editor without inline comments',
'Translate the save and resume button',
'Design the chat without message forwarding',
'Build a 3D component catalog without camera presets',
'Make a report on deleted messages',
'Write release notes for crash recovery',
'Build the API endpoint for restoring a draft',
'Create a static page on version history',
'Build a 3D viewer without box selection or camera presets',
'Fix the session recovery unit tests',
'Create an offline chat mockup, styling only',
'Build a calculator for message delivery costs',
'Add tracking changes to the analytics pipeline',
'Fix the pricing table after refresh',
'Build a music app with track changes on shuffle',
'Show a list of offline messages in the log file',
'Implement session recovery on the server',
'Add a version history table to the database']}
def load(folder):
 spec=importlib.util.spec_from_file_location('route',folder/'release/package/route.py')
 m=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(m)
 return m
def score(route):
 errors=[]
 sizes=[]
 for key,qs in groups.items():
  for q in qs:
   ids,body=route.select(q)
   if key!='!':sizes.append(len(body))
   if (key=='!' and set(ids)&set(groups)) or (key!='!' and key not in ids):errors.append([key,q,ids])
 return dict(misses=sum(x[0]!='!' for x in errors),false_topics=sum(x[0]=='!' for x in errors),max_chars=max(sizes),median_chars=statistics.median(sizes),errors=errors)
if __name__=='__main__':
 result=score(load(root))
 print(result)
 (root/'probes.json').write_text(json.dumps(result,indent=2))
