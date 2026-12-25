import unittest
from package import route
class MixedTargets(unittest.TestCase):
 def test_together(self):
  for scene in ['Reposition furniture on the floor','Move pawns across the board in a tabletop game','Drag booths around the hall','Add draggable objects']:
   q='Create a 3D workspace. '+scene+', edit notes and chat with the planner. Include threaded replies, attachments and an offline switch.'
   h=route.guidance(q,True)
   for key in ['screen axes','focus leaving','Type prose','reply IDs','real file picker','queue commit']:
    self.assertIn(key,h)
   self.assertLessEqual(len(h),1450)
 def test_exclusions(self):
  for action in ['Drag the camera','Drag the chat panel across the hall','No draggable objects','Display movement tokens','Transfer tokens across accounts']:
   self.assertNotIn('Type prose',route.guidance('Build a 3D viewer. '+action+' and chat with the planner.',True))
