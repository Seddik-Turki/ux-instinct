import unittest
from package import route
class Constraints(unittest.TestCase):
 def test_motion(self):
  for action in ['Drag the cover open on the spine.', 'Set the tilt angle.', 'The clamp swings through 120 degrees. Pull it open.']:
   self.assertIn('signed angle',route.guidance('Make a 3D editor. '+action,True))
 def test_static(self):
  for action in ['Orbit the model through 60 degrees.', 'Drag a bolt along the axis to slide it out.', 'Show a caption reading "Set the tilt angle".', 'Set the tilt angle of the camera.']:
   self.assertNotIn('signed angle',route.guidance('Make a 3D editor. '+action,True))
