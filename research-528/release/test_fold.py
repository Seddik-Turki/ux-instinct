import unittest
from package import route
class Fold(unittest.TestCase):
 def test_creases(self):
  for t in ('drag each flap independently about its vertical fold','drag the left panel around the crease','drag both wings around their horizontal fold lines','pull a flap about its fold'):
   self.assertTrue(route.angular_edit(t),t)
 def test_exclusions(self):
  for t in ('do not drag each flap about its fold','label reads "drag the panel around the fold"','drag files around the folder','drag the flap along the crease','orbit the camera around the fold','drag the panel around the fold automatically','video of users who drag a flap about its fold','drag the map around the fold'):
   self.assertFalse(route.angular_edit(t),t)
 def test_combined(self):
  t='Build a 3D print studio. Orbit a jacket, drag each flap independently about its vertical fold and set its angle in degrees. Include an editable synopsis, editable print specifications, saved editions of both texts that can be restored, and team chat with the printer. Use localStorage. Return one self-contained standalone HTML file.'
  cue=route.guidance(t,True)
  for term in ('Arrow keys','BOTH texts','unchanged since press','Sync tabs'):self.assertIn(term,cue)
  self.assertLessEqual(len(cue),1450)

