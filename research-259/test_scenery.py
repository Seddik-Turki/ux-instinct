import unittest
from package import route
class Scenery(unittest.TestCase):
 def test_movable_inventory(self):
  for phrase in ['a prop inventory showing coordinates','a set piece inventory with live positions','a scenery inventory with X and Z coordinates']:
   self.assertTrue(route.object_rows('Show '+phrase+'.'))
 def test_unrelated_inventory(self):
  for phrase in ['a static scenery inventory with coordinates','a prop inventory with stock levels','a furniture inventory showing warehouse coordinates','an equipment inventory without positions','a scenery inventory showing positions. Mouse-only.']:
   self.assertFalse(route.object_rows('Show '+phrase))
