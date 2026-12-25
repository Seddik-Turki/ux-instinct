from pathlib import Path
import sys,csv,hashlib
sys.path.insert(0,str(Path('../research-383').resolve()))
from cases import load
yes=[
 'The folding desk goes from 0 to 90 degrees. Drag its rim to open it.',
 'A dial spans 0–270°. Drag the dial to turn it.',
 'Let the technician pull the lid open around its hinge.',
 'A visitor drags the handle on each roof hatch to pivot the hatch.',
 'A student changes the opening angle by lifting the free edge of a lid.',
 'The shell rotates through 90 degrees. You can drag the shell and set its angle.',
 'Lift the hatch by dragging its rim. The hinge stops at 75 degrees.',
 'Drag a guard around the spindle to position it.',
 'Users can set the opening angle of the canopy.',
 'Set the angle of the hinged ramp with a slider.',
 'The flap has a 30° stop. Pull the flap to open it.',
 'The technician drags a handle to rotate a clamp around a bolt.',
 'A blank casting. Set the tilt angle using the inspector.',
 'Move the crank by dragging its grip around the axis.',
 'Let students rotate the prism by dragging its corner around the pivot.',
 'The armrest opens to 75 degrees. Users can drag it open.',
 'Allow the reader to drag the rigid cover open along the spine.',
 'Drag the boom about its pivot. Also let the operator orbit the camera.',
 'A stop at 110 degrees. Drag the shell open.',
 'The hardcover opens from 5 to 120 degrees about its binding. Drag the front edge to open it.']
no=[
 'The page opens to a 45 degree view. Drag to orbit the book.',
 'Drag the map to pan. Set the camera angle to 45 degrees.',
 'The model has a hinge. Drag the package onto the packing bench.',
 'Information only. Display the opening angle of the hatch.',
 'A drawer moves 60 cm. Drag it open.',
 'Drag a picture to rotate the canvas. Camera tilt 30 degrees.',
 'The lid can open to 115 degrees. No manual controls. Drag to orbit.',
 'The motor opens the hatch. Drag the timeline to rewind through 50 degrees.',
 'Set the camera opening angle.',
 'Do not set the opening angle of the hatch.',
 'An animation of an operator dragging the hatch open around its hinge.',
 'Render a screenshot of a control labelled “Set the opening angle of the hatch”.',
 'A caption instructs the operator to tilt a flap by dragging the edge.',
 'Play a recording of the crew tilting the vents by dragging the lower edge.',
 'Show a read-only exhibit with a lid at 45 degrees. Drag the lid to open it.',
 'Drag the cover image onto the book. The light has a 45 degree angle.',
 'Move a pulley by dragging its center. Show the current sun angle.',
 'Drag a bookmark to open a page. Show an orbit view at 60 degrees.',
 'The lid swings automatically on its hinge when you open the page.',
 'A video shows how to drag the cover open about the spine.',
 'Drag the slider to orbit the model through 360 degrees.',
 'The compass points to 40 degrees. The user can drag the label to reposition it.',
 'Drag the lid to open the settings dialog. Render a model on a 30° tilt.',
 'Read-only foldout. It is impossible to drag the hinge to adjust the opening angle.']
def evaluate(tag,pos,neg):
 mods={'baseline':load(Path('../research-392/fix/route.py'))}
 if Path('candidate/route.py').exists():mods['candidate']=load(Path('candidate/route.py'))
 with open(tag+'.csv','w',newline='',encoding='utf8') as f:
  w=csv.writer(f);w.writerow(['expected','prompt',*mods])
  for expected,qs in [(True,pos),(False,neg)]:
   counter=[0]*len(mods)
   for text in qs:
    q='Build a 3D workbench. '+text
    out=['signed angle' in mod.guidance(q,True) for mod in mods.values()]
    w.writerow([expected,text,*out])
    if expected!=out[-1]:print('miss',text)
    for i,x in enumerate(out):counter[i]+=int(x==expected)
   print(expected,counter,len(qs))
 for key,m in mods.items():
  cue=m.guidance(Path('../research-392/brief.txt').read_text().strip(),True)
  print(key,len(cue),'signed angle' in cue)
if __name__=='__main__':evaluate('development',yes,no)
