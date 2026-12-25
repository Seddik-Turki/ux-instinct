import unittest
from package import route
q='Build Soundcheck, a 3D stage planner for a touring jazz trio. On a 10 by 6 metre stage show a red keyboard, a blue drum kit and an amber upright bass. The tour manager can drag each instrument around the stage floor, name the show and switch between a perspective view and a top view. Include a list of all three instruments with their live X and Z positions in metres. Use a single canvas for the scene. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
class Placement(unittest.TestCase):
 def test_movement(self):
  x=route.guidance(q,True)
  for term in ['focusable buttons','Arrow keys','pointer','grab only','capture loss','undo','native inputs']:
   self.assertIn(term,x)
 def test_scope(self):
  for text in ['Build a product list.',q.replace('list','legend'),q+' No keyboard controls.',q+' Use a read-only list.']:
   self.assertNotIn('Arrow keys nudge',route.guidance(text,True))
