import sys
sys.path.insert(0,'release')
from package import route
yes=['turn each slat about its own hinge','rotate individual components','rotate the two wings around the hub','rotate the blue blade around the shaft','drag a vane to adjust its angle','change the angle of each hinged panel','swing the door around its hinge','drag the free end of each arm to rotate it','swivel the mirror around a pin','pivot the left wing about a joint']
no=['rotate the view around the model','rotate the camera around a hinge','turn panels on and off','show a fixed model with the camera rotating around it','spin the globe','rotate the parts automatically on a timer','turn the handles off','rotate the model for inspection','rotate the scene with orbit controls','avoid rotating any wings']
for want,group in [(True,yes),(False,no)]:
 for action in group:
  h=route.guidance('Build a 3D studio. Let people '+action+' and chat with a designer.',True)
  if ('signed angle' in h)!=want:print(want,action)
