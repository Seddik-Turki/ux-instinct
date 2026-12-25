from package import route
import unittest
class SceneRows(unittest.TestCase):
 def test_select(self):
  for s in ['scene tree','layers panel for selecting objects','object browser','outliner of placed items','scene hierarchy']:
   q='Build a 3D room planner. Drag furniture. Include a '+s+'.'
   h=route.guidance(q,True)
   self.assertIn('Arrow keys nudge',h,s)
   if 'selectiontree' in route.plan(q)[0]:self.assertIn('tree navigation',h)
 def test_noise(self):
  for s in ['to-do list','list of rendering options','object browser for purchase','layers panel for textures','static scene tree','scene hierarchy diagram','scene tree. Mouse only']:
   self.assertFalse(route.object_rows('Build a 3D editor. Drag furniture. Include a '+s+'.'),s)
