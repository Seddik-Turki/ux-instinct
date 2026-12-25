from cases2 import *
import collections
old=load(Path('../research-393/candidate/route.py'))
new=load(Path('release/package/route.py'))
assert hashlib.sha256(next(Path('.').glob('*.zip')).read_bytes()).hexdigest()=='1eb34b0386bdb3efdb7297c325e1df61d410e489124bfc5dac3ca34406edf9bb'
tasks=[
'Each archive box opens to 120 degrees. Pull the top open.',
'Set the fold angle of the travel map at each crease.',
'Users drag the support around the axle while the camera stays in position.',
'Choose an opening angle for the instrument case.',
'Pull the bar to change how far it swings. It has a 70 degree limit.',
'Drag the flap open. It can travel up to 120 degrees.',
'Let reviewers adjust the joint angle of the articulated lamp.',
'The display folds back up to 160°. Drag the bezel to fold it.',
'Rotate each arm around its hinge.',
'Drag the sun visor down around its mounting pin.',
'No live animation is needed, but let reviewers drag the top around its hinge.',
'The lectern can be tilted from 10 to 55 degrees using its handle.',
'Drag the observer viewpoint around the central pin.',
'Drag a file to open the proof. Its watermark is rotated 25 degrees.',
'Include an illustration of a worker dragging the cover around the hinge.',
'Reviewers are prohibited from adjusting the opening angle.',
'An instruction card reads “Rotate the arm around the hinge”.',
'Review a clip of a person pulling the door around its hinge.',
'Show the reviewer how to drag the handle around the spindle in a help article.',
'The chat has a message saying “Drag the key around the pin”.',
'Drag a thumbnail to open a new thread. The adjacent proof opens at 35 degrees.',
'The printed assembly manual contains the sentence “Adjust the joint angle”.',
'The reviewer can orbit the camera around the arm and drag the model across the table.',
'Adjust the tilt angle of a map as you explore the terrain.']
with open('transfer.csv','w',encoding='utf8',newline='') as f:
 w=csv.writer(f);w.writerow(['context','expected','task','old','new','length'])
 for context in ['Build a 3D inspection app. ','Build a design review desk with a 3D preview, editable specifications and a conversation per project. ']:
  scores=collections.Counter()
  for i,task in enumerate(tasks):
   q=context+task
   x,y=[m.guidance(q,True) for m in [old,new]]
   a,b=['signed angle' in v for v in (x,y)]
   expected=i<12
   scores[expected,'old']+=a==expected;scores[expected,'new']+=b==expected
   w.writerow([context,expected,task,a,b,len(y)])
   if b!=expected:print(i,task)
  print(scores)

