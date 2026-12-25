import unittest
from package import route
from test_wheel import brief
class Modifier(unittest.TestCase):
 def test_default(self):
  s=route.guidance(brief,True)
  self.assertIn('unmodified wheel zoom',s)
  self.assertIn('scroll/resize',s.lower())
  self.assertLessEqual(len(s),1450)
 def test_assigned(self):
  for q in [' Reserve Ctrl+wheel for the camera.', ' Fixed scale.', ' No zoom.']:
   self.assertNotIn('unmodified wheel zoom',route.guidance(brief+q,True))
