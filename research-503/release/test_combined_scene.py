import unittest
from package import route
class Combined(unittest.TestCase):
 def test_combined(self):
  for obj in ['script','production notes','screenplay']:
   q='Build a 3D set design workspace for three productions. Drag props across the floor, orbit the camera, edit the '+obj+' and chat with the director. Include an offline switch and localStorage.'
   h=route.guidance(q,True)
   for key in ['grabbing pointer','screen axes','Undo','remote Send','queue commit']:
    self.assertIn(key,h)
   self.assertLessEqual(len(h),route.LIMIT)
   for x in ['view the props','drag to orbit','move the camera','drag the chat panel','never drag props','read-only props']:
    self.assertNotIn('remote Send',route.guidance(q.replace('Drag props',x),True))
 def test_code(self):
  self.assertFalse(route.guidance('Write a script for a 3D production workspace with chat to deploy with bash.',True))
