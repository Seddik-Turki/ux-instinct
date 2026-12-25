from cases import *
prompts=[
 (True,'The parts table must be read only. Drag either door about its side hinge.'),
 (True,'Rotate the blades and chat with a technician. The audit log is read-only.'),
 (True,'Visitors may tilt the mirrors on their shafts. Include a noninteractive blueprint.'),
 (True,'The manual is view only, but users can rotate the panels.'),
 (True,'The price list is read-only. Turn each handle and chat with the shop.'),
 (True,'Rotate either shutter on its hinge. Include a non-interactive legend.'),
 (True,'Add view-only annotations, then let the technician pivot the wing on its pin.'),
 (True,'Display a read-only checklist while operators move the arm through a quarter turn.'),
 (False,'Make the viewport read-only. Show how to rotate the panels.'),
 (False,'Add a read-only schematic. Do not turn the arms on their pins.'),
 (False,'A read-only parts list explains how to swivel the handles.'),
 (False,'A read-only instruction panel says “Rotate the arms”.'),
 (False,'A noninteractive document contains an animation of the slats turning about a hinge.'),
 (False,'Rotate the camera around a read-only model with movable arms.'),
 (False,'Do not rotate the arms. Include automatic rotation of the camera.'),
 (False,'The robot will rotate the arms automatically. Include a read-only checklist.'),
 (False,'Rotate the model on its stand. The parts table is read-only.'),
 (False,'The parts list is read only and the entire 3D view is view-only. Rotate the arms in the demo.'),
 (False,'Auto-rotate the camera. The technician cannot rotate the arm.'),
 (False,'Show a noninteractive chart of how to turn the blades.')]
for name in ['original','candidate']:
 mod=load(Path('../research-382/fix/route.py') if name=='original' else Path('candidate/route.py'))
 good=0
 for expected,p in prompts:
  q='Create a 3D workshop. '+p
  h=mod.guidance(q,True)
  ok=('signed angle' in h)==expected
  good+=int(ok)
  if not ok:print(name,p)
  if 'chat with' in p and 'remote Send' not in h:print('missing chat guidance',name,p)
 print(name,good,len(prompts))
