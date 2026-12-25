from package import route
import unittest
class Target(unittest.TestCase):
 def test_target(self):
  h=route.guidance('Build a 3D stage editor. Drag props on a floor and orbit the camera. Include a scenery inventory showing live X and Z coordinates.',True)
  for phrase in ['Only focused item','Ignore camera buttons','Test render and picking']:
   self.assertIn(phrase,h)
 def test_viewer(self):
  self.assertNotIn('Only focused item',route.guidance('Build a read-only orbit viewer for a single 3D model.',True))
