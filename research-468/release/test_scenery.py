import unittest
from package import route
class Scenery(unittest.TestCase):
 def test_movable_inventory(self):
  for phrase in ['a prop inventory showing coordinates','a set piece inventory with live positions','a scenery inventory with X and Z coordinates']:
   self.assertTrue(route.object_rows('Show '+phrase+'.'))
 def test_unrelated_inventory(self):
  for phrase in ['a static scenery inventory with coordinates','a prop inventory with stock levels','a furniture inventory showing warehouse coordinates','an equipment inventory without positions','a scenery inventory showing positions. Mouse-only.']:
   self.assertFalse(route.object_rows('Show '+phrase))
 def test_positions_before_inventory(self):
  self.assertTrue(route.object_rows("Show coordinates in the fixture inventory."))
  self.assertTrue(route.object_rows("Keep an exhibit inventory showing X/Z."))
  self.assertTrue(route.object_rows("Add an inventory with each model's coordinates."))
 def test_secondary_display(self):
  for phrase in ["A locked exhibit inventory with positions", "an inventory, then show positions on the canvas only", "a printable inventory of parts with coordinates","a prop inventory with shop coordinates"]:
   self.assertFalse(route.object_rows(phrase))
