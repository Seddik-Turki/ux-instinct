from package import route
import unittest
class Sight(unittest.TestCase):
 def test_flap(self):
  q='Build a 3D print studio. Orbit a jacket, drag each flap independently about its vertical fold and set its angle in degrees. Include an editable synopsis, editable print specifications, saved editions of both texts that can be restored, and team chat with the printer. Use localStorage. Return one self-contained standalone HTML file.'
  s=route.guidance(q,True)
  self.assertIn('Tab at 680x360. Fit model + slider.',s)
  self.assertLessEqual(len(s),1450)
 def test_short(self):
  self.assertIn('caret and Send visible',route.guidance('Build a messaging app for a studio.',True))
  for q in ['Build a static poster.','Build an orbit-only viewer.','Build a messenger.']:
   self.assertNotIn('Tab at 680x360. Fit model + slider',route.guidance(q,True) or '')
