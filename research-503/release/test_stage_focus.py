from package import route
import unittest
class StageFocus(unittest.TestCase):
 def test_scene(self):
  q='Build a 3D stage editor. Drag props on a floor and orbit the camera. Include a scenery inventory showing live X and Z coordinates.'
  h=route.guidance(q,True)
  for phrase in ['Focus by Tab','remap last pointer to floor','keep redo','Arrow keys nudge','until keyup, blur or focus change','Leave native inputs alone']:
   self.assertIn(phrase,h)
 def test_no_extra_bindings(self):
  self.assertNotIn('Focus by Tab',route.guidance('Build a 3D scene editor with draggable pieces on a floor, orbit and a static inventory of parts.',True))
