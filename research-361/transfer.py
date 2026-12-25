from publishing import load
from pathlib import Path
import json
yes=[
 'I want to twist the individual fins around a common spindle.',
 'The user tilts each louvre along its axis with a drag.',
 'Allow each flap to rotate around its fixed axis.',
 'Operators drag each shutter around its own vertical pin.',
 'Let me tilt the slats about their long axes.',
 'People swivel each door on a side hinge.',
 'Users can rotate either shutter about its own hinge.',
 'Let me spin the individual gears by hand.',
 'Provide a way to set the angle of a single vane.',
 'Let people tilt the blades around their own axes.',
 'Each mirror should pivot around its hinge as I drag.',
 'Allow adjusting the angle of the fins.']
no=[
 'Tilt the camera as I drag across the hinges.',
 'Automatically tilt each slat around its axle at noon.',
 'Do not let me drag the shutters around the fixed pins.',
 'I should be able to rotate my view around the main shaft.',
 'Show an animation of three vanes rotating around their shared axle.',
 'Let me turn off the shutters in the layer list.',
 'Allow an automatic rotation of the fins at startup.',
 'The slats tilt around their central axle when the simulation starts.',
 'Click a hinge to read the panel angle.',
 'Each roof panel can be selected but never rotated.',
 'Pan and zoom the camera to inspect the louvers.',
 'The entire model spins on a turntable.']
rows=[]
for n in [358,361]:
 m=load(n)
 for expected,group in [(True,yes),(False,no)]:
  for i,p in enumerate(group):
   s=m.guidance('Create a 3D exhibit configurator. '+p+' Include editable installation notes and chat with the curator.',True)
   rows.append(dict(n=n,expected=expected,i=i,fired='signed angle' in s,chars=len(s)))
  print(n,expected,[r['i'] for r in rows if r['n']==n and r['expected']==expected and r['fired']])
Path('transfer.json').write_text(json.dumps(rows,indent=2))
