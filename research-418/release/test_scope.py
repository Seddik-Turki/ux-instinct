import unittest
from package import route
class Scope(unittest.TestCase):
 def test_local(self):
  for feature in ['read-only parts table','view-only drawings','noninteractive legend','automatic rotation of the camera']:
   q='Make a 3D workshop. Add a '+feature+'. Allow each flap to rotate about a pin.'
   self.assertIn('signed angle',route.guidance(q,True),feature)
 def test_veto(self):
  for phrase in ['Do not turn the arms.', 'A read-only model. Rotate the arms.', 'Show a noninteractive chart of how to turn the blades.', 'Only the motor can turn the arms.', 'Auto-rotate the camera.']:
   self.assertNotIn('signed angle',route.guidance('Build a 3D editor. '+phrase,True),phrase)
