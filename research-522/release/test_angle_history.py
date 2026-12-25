import unittest
from package import route
class AngleHistory(unittest.TestCase):
 def test_scope(self):
  q='Build a 3D workshop. Let users turn each vane about its shaft.'
  h=route.guidance(q,True)
  for term in ['to keyup despite slider changes','Separate taps','focused scene or angle slider','Ignore typing and IME']:self.assertIn(term,h)
  self.assertNotIn('angle slider',route.guidance('Build a chat app with a volume slider.',True))
 def test_budget(self):
  self.assertLessEqual(len(route.angular_checks({'chat','outbox'},['--thread','--files'])),1450)
