import unittest
from package import route
class Angular(unittest.TestCase):
 def test_hinge(self):
  for action in ['rotate parts','swivel the doors','turn each vane about its shaft','rotate the leaves around the post']:
   q='Build a 3D design editor. Let designers '+action+', edit notes and chat with suppliers. Include threaded replies, attachments and an offline switch.'
   h=route.guidance(q,True)
   for k in ['fixed pivot','remote Send','queue commit','reply IDs','real file picker','signed angle','Escape','redo']:
    self.assertIn(k,h)
   self.assertLessEqual(len(h),1450)
 def test_orbit(self):
  for action in ['rotate the camera around the post','rotate the model for inspection','drag to orbit','rotate around the pivot','turn off shadows','rotate parts automatically','do not rotate parts','never let users turn the blades']:
   self.assertNotIn('signed angle',route.guidance('Build a 3D viewer. Users '+action+'.',True))
