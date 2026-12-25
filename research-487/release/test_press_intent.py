import unittest
from package import route
class PressIntent(unittest.TestCase):
 def test_mixed(self):
  q='Build a furniture studio. Orbit a 3D cabinet, drag each door around its hinge and set both angles in degrees. Each piece has an editable design brief, editable workshop notes, saved editions of both texts that the designer can restore, and a team chat with the maker. Use localStorage. Return one self-contained standalone HTML file.'
  cue=route.guidance(q,True)
  self.assertLessEqual(len(cue),1450)
  for term in ('Send once per rev unchanged since press.', 'Retire sent history', 'Keep later edits','Replace/rebind cleared composer.', 'unmodified wheel zoom','Arrow keys','BOTH texts','Bind Send click directly'):
   self.assertIn(term,cue)
  for extra in [' Send on pointerdown.', ' No Send button.', ' Send the latest draft on release.']:
   self.assertNotIn('unchanged since press',route.guidance(q+extra,True))
 def test_shared(self):
  cue=route.guidance('Build an offline team chat with shared drafts in localStorage.',True)
  self.assertIn('between press and click',cue)
  for q in ['Build a static chat illustration.','Build a stock chart.','Build an offline team chat with no Send button.']:
   self.assertNotIn('between press and click',route.guidance(q,True) or '')
