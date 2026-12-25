from package import route
import unittest
class ComposerHistory(unittest.TestCase):
 def test_combined(self):
  q="Build a furniture studio. Orbit a 3D cabinet, drag each door around its hinge and set both angles in degrees. Each piece has an editable design brief, editable workshop notes, saved editions of both texts that the designer can restore, and a team chat with the maker. Use localStorage. Return one self-contained standalone HTML file."
  s=route.guidance(q,True)
  for token in ['Replace/rebind cleared composer.', 'Retire sent history across tabs.', 'Clear sent draft on same rev.', 'Keep later edits.', 'Arrow keys', 'unmodified wheel zoom', 'BOTH texts', 'Honor multiline/IME.','Check postMessage source.']:
   self.assertIn(token,s)
  self.assertLessEqual(len(s),1450)
  for extra in [' Keep the same textarea node.', ' Never replace the composer element.']:
   self.assertNotIn('Replace/rebind cleared composer.',route.guidance(q+extra,True))
  self.assertNotIn('Replace/rebind cleared composer.',route.guidance('Create a static page about a furniture studio.',True) or '')
