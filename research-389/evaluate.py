from pathlib import Path
import sys,csv
sys.path.insert(0,str(Path('../research-383').resolve()))
from cases import load
yes=['Tilt each panel by dragging its front edge','Drag the leading edge of a vent to set its angle','Drag a shutter by its bottom edge to tilt it','Tilt the leaves by dragging their outer edges','Users can tilt each slat by dragging it','Set the angle of each vent','Drag the outer edge of the flap to adjust its angle','Tilt a blade by dragging the tip','Let the user tilt the left panel by dragging the lower edge','Tilt a roof vent on its rear hinge','Tilt each vent by dragging its edge','Tilt a panel by dragging its front edge and chat with the grower','Tilt each vent by dragging its edge. Include a read-only reference manual.']
no=['Tilt the camera by dragging its front edge','Tilt the whole model by dragging it','Disable tilting each panel by dragging its edge','Do not tilt the vents by dragging them','Show a video of users tilting each panel by dragging its edge','Only the motor can tilt the vent on its rear hinge','Tilt a picture by dragging its edge','Drag the front edge of a panel to resize it','Render a noninteractive diagram. Tilt each vent by dragging its edge','Show a label reading "Tilt each panel by dragging its front edge"','Drag a camera by its bottom edge to tilt it','Show how to tilt the vent on its rear hinge','Set the angle of the camera','Tilt a panel automatically on a timer','A user cannot tilt each vent by dragging its edge','An animation of users tilting each panel by dragging its front edge']
for name,folder in [('original',Path('../research-388/fix')),('candidate',Path('candidate'))]:
 if not folder.exists():continue
 mod=load(folder/'route.py')
 rows=[]
 for expected,examples in [(True,yes),(False,no)]:
  for text in examples:
   q='Build a 3D configurator. '+text
   h=mod.guidance(q,True)
   rows.append([expected,'signed angle' in h,text])
 with open(name+'.csv','w',newline='') as f:csv.writer(f).writerows(rows)
 print(name,len(rows),[q for e,g,q in rows if e!=g])
 h=mod.guidance(Path('../research-388/brief.txt').read_text().strip(),True)
 print(name,len(h),'signed angle' in h,'remote Send' in h)

