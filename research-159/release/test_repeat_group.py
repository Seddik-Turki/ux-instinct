from package import route
import unittest
class Hold(unittest.TestCase):
 def test_scope(self):
  q='Build a 3D furniture editor. Drag furniture on the floor. Show the object list.'
  text=route.guidance(q,True)
  for part in ['repeated keydowns until keyup','Separate taps undo separately','blur or focus change','Leave native inputs alone','capture loss','overlapping text']:
   self.assertIn(part,text)
  self.assertLessEqual(len(text),1450)
  for x in [q+' No keyboard controls.',q.replace('object list','shopping list'),'Build a document editor with a list of chapters.','Build a 3D museum. Drag to orbit the camera.']:
   self.assertNotIn('repeated keydowns',route.guidance(x,True))
