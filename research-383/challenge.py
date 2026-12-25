from cases import *
# Set before evaluation. An incidental permission elsewhere cannot authorize a static scene.
positives=[
'An operator can swivel the mirror on a shaft. The product specs are read-only.',
'The report must be read only. The artist can rotate each blade.',
'Show the static angle legend. Pivot the arm around the hub.',
'Rotate the louvers around individual pins. The assembly diagram is view-only.',
'A noninteractive list of captions sits next to the editor. Let users rotate the arms.',
'Turn the boom around a central pin. Auto-rotate the camera.',
'The log is read-only. Turn each lever around its hinge.',
'Include a fixed backdrop. Drag the left panel around its hinge.',
'Use a read-only version history. Designers can change the angle of each slat.',
'View-only project metadata. Visitors can rotate the wings.',
'The sidebar is view only. Let visitors tilt each mirror around its central axis.',
'Rotate the hinged panels and chat with the installer. All prices must remain read-only.']
negatives=[
'Animate the arms as the film plays. No manual rotation.',
'Include a read-only model with instructions to turn the hinges.',
'Show a noninteractive legend next to an animation of rotating the blades.',
'Read-only labels. Nobody can rotate the arms.',
'Use a read-only description of how to rotate the hinges.',
'Show text saying “Turn the panels” and no working controls.',
'An instruction card says “Rotate the arm”.',
'Include automatic rotation of the camera. Turn the arm off.',
'The model is locked. Users cannot rotate the arms.',
'Display a noninteractive diagram explaining how to rotate the panels.',
'Create a camera that can rotate around a central shaft.',
'The gallery label is view-only. Play a film of a worker turning the blades.']
with open('challenge.csv','w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['expected','prompt','original','candidate'])
 for group in [positives,negatives]:
  modules=[load(p) for p in [Path('../research-382/fix/route.py'),Path('candidate/route.py')]]
  for p in group:
   q='Build a 3D workshop. '+p
   want=group is positives
   got=['signed angle' in m.guidance(q,True) for m in modules]
   w.writerow([want,p,*got])
   if got[-1]!=want:print('miss',p)
