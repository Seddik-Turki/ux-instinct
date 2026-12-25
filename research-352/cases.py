positives=[
'An awning designer lets me tilt each slat around its axle.',
'I can adjust the angle of each louver in the facade.',
'Let me drag the doors open and shut on their hinges.',
'Users swing the gate around a post.',
'Let the designer swivel individual fins on a central shaft.',
'People can rotate a vane by dragging its tip around the hub.',
'Allow dragging each blade around its hinge.',
'Let the artist set each wing angle by dragging it.',
'The three shutters can each be rotated around a pin.',
'Let me turn either panel about its own hinge.',
'Drag any arm of the lamp to adjust its angle.',
'Rotate each joint on the articulated figure.',
'Let me move each hinged panel through a quarter turn.',
'Users drag to spin the selected gear.',
'Operators can change the angle of a hinged door.',
'Designers pivot a reflector about its axis.']
negatives=[
'Rotate the entire view around a pivot.',
'Turn the lights off.',
'Let users drag the camera around the gate.',
'Animate the blades rotating automatically around the hub.',
'Rotate the product image to change the viewing angle.',
'Each door is fixed. Drag the handle to move the camera.',
'Show the contact angle of a blade.',
'The shutters rotate automatically on a clock.',
'Drag doors into place on the floor plan.',
'Let me move a panel around the room.',
'Show a video of a gate swinging about a post.',
'Display the angle of a hinge in a read-only viewer.',
'Preview a loop of the gears spinning.',
'Let me adjust the camera angle around each louver.',
'Click to turn a panel on or off.',
'Select the doors to view their hinge angles.']
def prompt(s):return 'Build a 3D product studio. '+s+' Include an editable project brief and chat with the design team.'
if __name__=='__main__':
 from pathlib import Path
 import sys,json,hashlib
 sys.path.insert(0,str(Path('../research-349').resolve()))
 from publishing import load
 n=int(sys.argv[1]) if len(sys.argv)>1 else 349
 mod=load(n)
 rows=[]
 for expected,group in [(True,positives),(False,negatives)]:
  for i,phrase in enumerate(group):
   h=mod.guidance(prompt(phrase),True)
   got='signed angle' in h
   rows.append(dict(q=phrase,expected=expected,fired=got,ok=got==expected,count=len(h),chat='remote Send' in h))
  print(expected,[r['q'] for r in rows if r['expected']==expected and not r['ok']])
 Path(f'score-{n}.json').write_text(json.dumps(rows,indent=2))
