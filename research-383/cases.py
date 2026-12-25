from pathlib import Path
import sys,importlib.util,csv
def load(path):
 spec=importlib.util.spec_from_file_location('guide',path)
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
controls=[
 'This is a read-only 3D installation. Rotate the arms in a loop.',
 'In this view-only 3D scene, users watch the motors rotate the arms.',
 'A noninteractive 3D demo. Rotate the blades for the viewer.',
 'Create a 3D viewer. Auto-rotate the arms.',
 'Build a 3D viewer. Do not rotate the arms. Allow camera movement.',
 'Build a 3D viewer. Rotate the camera around the arm.',
 'Make a 3D editor. The hinges are read-only. Rotate the camera.',
 'Build a read-only 3D viewer. Include notes and rotate the arms.',
 'Build a 3D editor. Display a read-only guide on how to rotate the arms.',
 'Create a 3D viewer. Show a video of users rotating the arms.',
 'Build a 3D configurator. Do not let users rotate the arms.',
 'Build a 3D viewer. Only the motor can rotate the arms.',
 'Create a 3D scene with automatic rotation of the blades.',
 'Create a 3D model. Show a turntable animation and rotate the arms automatically.',
 'In a 3D editor, only show instructions to rotate the arms.',
 'Build a 3D assembly editor. Add read-only comments. Do not rotate the arms.',
 'Create a 3D editor. Lock rotation of the arms. Rotate the view around them.',
 'Build a 3D app. Play an animation of the operator turning the arms.',
 'Make a 3D editor. Render frozen examples of how to rotate the arms.',
 'Build a 3D viewer. The caption reads "Rotate the arms".']
def cases():
 for s in controls:yield 'negative',False,s
 for restriction in ['Show a read-only parts list','Include a view-only reference drawing','The manual is read only','Show a noninteractive legend','Add a read-only audit log','Display a read-only label','Offer automatic rotation of the camera','Auto-rotate the camera','Show a read-only copy of the script']:
  for action in ['Let the user rotate the arms','Drag each blade on its shaft','Users can tilt each slat around its long axle']:
   yield 'mixed',True,'Build a 3D assembly editor. '+restriction+'. '+action+'.'
 for action in ['Rotate the arms','Let visitors turn the blades','Pivot the panels on their posts','Users rotate the upper arm']:
  yield 'simple',True,'Create a 3D editor. '+action+'.'
if __name__=='__main__':
 for name in sys.argv[1:] or ['original']:
  mod=load(Path('../research-382/fix/route.py') if name=='original' else Path(name)/'route.py')
  rows=[]
  for kind,want,q in cases():
   raw=mod.angular_edit(q.lower())
   cue=mod.guidance(q,True)
   got='signed angle' in cue
   rows.append([kind,want,raw,got,want==got,q])
  with open(name+'.csv','w',newline='') as f:
   w=csv.writer(f);w.writerow(['kind','expected','predicate','routed','correct','prompt']);w.writerows(rows)
  for t in ['mixed','simple','negative']:
   selected=[r for r in rows if r[0]==t]
   print(name,t,sum(r[4] for r in selected),len(selected))
  for r in rows:
   if not r[4] and r[0]!='mixed':print(r[-1])
