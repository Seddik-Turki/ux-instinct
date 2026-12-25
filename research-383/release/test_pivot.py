import unittest
from package import route
class Pivot(unittest.TestCase):
 def test_singular(self):
  h=route.guidance('Build a 3D editor. Let visitors rotate the doors on their hinges and chat with a carpenter.',True)
  for term in ['perpendicular to projected axle','reproject the grip','Avoid direct frame reads','fixed pivot','Group repeats']:
   self.assertIn(term,h)
  self.assertNotIn('projected axle',route.guidance('Build a 3D viewer that only orbits around a product.',True))
 def test_options(self):
  for m in [set(),{'chat'},{'chat','outbox'}]:
   for flags in [[],['--thread'],['--files'],['--files','--thread']]:
    self.assertLessEqual(len(route.angular_checks(m,flags)),route.LIMIT)
