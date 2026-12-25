from pathlib import Path
import sys,csv
sys.path.insert(0,str(Path('../research-383').resolve()))
from cases import load
positive=['Let operators tilt the two shutters by dragging their lower edges','A curator tilts each mirror by dragging its top corner','Visitors can adjust the angle of a roof vent','Adjust each vent angle by dragging it','Drag the free edge of the panel to tilt it','Users should tilt any flap by dragging the outer edge','Allow each vent to pivot on its rear hinge','The user can tilt each hinged panel by pulling its leading edge','Tilt both doors by dragging them','Let the operator tilt a flap by dragging its handle']
negative=['A read-only schematic shows how to tilt the vent by dragging it','No one may tilt the panel by dragging its edge','Play footage of a gardener tilting the vent by dragging its bottom edge','Print the words “Tilt the vent by dragging its lower edge”','Tilt the orbit camera by dragging it','Allow each vent to open on a timer','The controller will tilt the vents on their rear hinges','This is a noninteractive demo of tilting each vent by dragging it','Tilt a panel by dragging a slider in a training video','Display instructions to tilt the vents by dragging them']
with open('holdout.csv','w',newline='') as f:
 w=csv.writer(f)
 for name,folder in [('original',Path('../research-388/fix')),('candidate',Path('candidate'))]:
  mod=load(folder/'route.py')
  for expected,tests in [(True,positive),(False,negative)]:
   misses=[]
   for t in tests:
    got='signed angle' in mod.guidance('Create a 3D exhibit. '+t+'.',True)
    if expected!=got:misses.append(t)
    w.writerow([name,expected,got,t])
   print(name,expected,len(tests)-len(misses),misses if name=='candidate' else '')
