import unittest
from package import route
class Recovery(unittest.TestCase):
 def test_focus(self):
  s=route.guidance('''Build Strata, a 3D exhibition planner for a science museum. A curator can drag three exhibits across the floor of a 14 by 10 metre gallery and orbit the camera or view the gallery from the front, left, right and back. The exhibits are a red dinosaur skull called Cretaceous Giants, a blue planet on a stand called Oceans Beyond Earth and a yellow crystal cluster called Minerals Under Pressure. Include an editable exhibition title and an exhibit inventory showing live X and Z coordinates in metres. Draw the gallery in a single canvas. Return one complete standalone HTML file in a single fenced HTML block. No external resources or web access. Use only this synthetic project.''',True)
  for part in ['key release/blur','never mid-drag','Leave native inputs alone','blur or focus change']:self.assertIn(part,s)
  self.assertLessEqual(len(s),1450)
