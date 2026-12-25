import unittest
from package import route
class SceneType(unittest.TestCase):
 def test_labels(self):
  q='Build Soundcheck, a 3D stage planner for a touring jazz trio. On a 10 by 6 metre stage show a red keyboard, a blue drum kit and an amber upright bass. The tour manager can drag each instrument around the stage floor, name the show and switch between a perspective view and a top view. Include a list of all three instruments with their live X and Z positions in metres. Use a single canvas for the scene. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
  text=route.guidance(q,True)
  for part in ['split pane','tight tracking','Measure canvas labels','overlapping text','Arrow keys','capture loss']:
   self.assertIn(part,text)
  self.assertLessEqual(len(text),1450)
  self.assertNotIn('Measure canvas labels',route.guidance('Make a pricing table for three subscription plans.',True))
