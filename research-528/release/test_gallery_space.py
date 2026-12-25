import unittest
from package import route
class Space(unittest.TestCase):
 def test_room(self):
  q='Build a 3D exhibition planner. Drag exhibits around the museum gallery. Show an exhibit inventory with coordinates. Orbit the camera.'
  self.assertIn('Arrow keys nudge selection',route.guidance(q,True))
  self.assertNotIn('gallery',route.plan(q)[0])
  self.assertIn('gallery',route.plan(q+' Include a gallery of saved views.')[0])
 def test_images(self):
  self.assertIn('gallery',route.plan('Build a gallery of photographs.')[0])
