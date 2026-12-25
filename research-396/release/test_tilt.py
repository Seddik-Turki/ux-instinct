import unittest
from package import route
class Tilt(unittest.TestCase):
 def test_manual(self):
  for task in ['Tilt each panel by dragging its front edge','Drag a shutter by its bottom edge to tilt it','Tilt a roof vent on its rear hinge']:
   h=route.guidance('Build a 3D configurator. '+task+'. Include a conversation with a technician.',True)
   for phrase in ['fixed pivot','slider changes','remote Send']:self.assertIn(phrase,h)
 def test_exclusions(self):
  for task in ['Tilt the camera by dragging its front edge','Never tilt the panel by dragging its edge','Show a video of users tilting each panel by dragging its edge','Only the motor can tilt the vent on its rear hinge']:
   self.assertNotIn('signed angle',route.guidance('Build a 3D configurator. '+task,True))
