import unittest
from package import route
brief="Build a 3D folding case workshop. Three products have independently hinged left and right covers. Drag each cover to rotate around its hinge, set the two fold angles in degrees and orbit the view. Include editable packing instructions, editable cover copy, saved editions to restore both texts, and a team chat per product. Use localStorage. Return one standalone HTML file."
class Wheel(unittest.TestCase):
 def test_focus(self):
  s=route.guidance(brief,True)
  for term in ['wheel zoom','Separate orbit','Pick visible geometry','Arrow keys','Escape','Keep later edits']:
   self.assertIn(term,s)
  self.assertLessEqual(len(s),1450)
 def test_constraints(self):
  for q in ['No zoom.','Preserve page scrolling.','Fixed camera distance.','Orbit only.','Keep wheel shortcuts.','Embedded on a long page.','Keyboard only.']:
   self.assertNotIn('wheel zoom',route.guidance(brief+' '+q,True))
  self.assertNotIn('wheel zoom',route.guidance('Build a team chat app.',True))
