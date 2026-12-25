from pathlib import Path
import csv,sys
sys.path.insert(0,str(Path('../research-383').resolve()))
from cases import load
tasks={
 'direct':[
 'The operator can tilt a reflector by pulling the lower edge.',
 'Drag the free corner of a door to adjust its angle.',
 'The worker can tilt each blade by dragging a handle.',
 'A visitor drags the handle on each roof hatch to pivot the hatch.',
 'Tilt the three flaps by dragging their tips.',
 'Pull the outside edge to set the angle of either panel.',
 'An operator can tilt any vent on its front hinge.',
 'Drag an upper corner of a mirror to tilt it.',
 'A student changes the opening angle by lifting the free edge of a lid.',
 'The fitter may tilt each blade by dragging the leading edge.'],
 'passive':[
 'Play a recording of the crew tilting the vents by dragging the lower edge.',
 'The actuator will tilt a blade on its rear hinge.',
 'Only the software can tilt each reflector on its vertical axis.',
 'Display the phrase “Tilt the reflector by dragging its edge”.',
 'Render a label that reads “Tilt a vent by dragging its edge”.',
 'A video demonstrates how to tilt the panel by dragging it.',
 'A caption instructs the operator to tilt a flap by dragging the edge.',
 'Do not allow the guest to tilt the mirrors by dragging their edges.',
 'Drag the lower edge of the photo to resize it.',
 'Users tilt the camera by dragging the top corner.']}
with open('transfer.csv','w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['group','expected','original','candidate','task'])
 for group,items in tasks.items():
  mods=[load(p/'route.py') for p in [Path('../research-388/fix'),Path('candidate')]]
  scores=[0,0]
  for task in items:
   want=group=='direct'
   got=['signed angle' in mod.guidance('Build a 3D exhibit. '+task,True) for mod in mods]
   for i,v in enumerate(got):scores[i]+=int(v==want)
   if got[-1]!=want:print('Miss',task)
   w.writerow([group,want,*got,task])
  print(group,scores)
